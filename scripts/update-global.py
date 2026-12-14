#!/usr/bin/env python3
"""Synchronize the portable pstack package in ~/.agents/skills."""

import argparse
from contextlib import contextmanager, nullcontext
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import zipfile


SOURCE = "https://github.com/leonelfame/pstack-mirrors.git"
STATE = "pstack-mirrors-global.json"
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
HASH = re.compile(r"[0-9a-f]{64}")


class UnsafePath(ValueError):
    pass


def kind(path):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return None
    if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise UnsafePath(f"Refusing to follow a link or junction: {path}")
    if stat.S_ISDIR(info.st_mode):
        return "directory"
    if stat.S_ISREG(info.st_mode):
        return "file"
    raise UnsafePath(f"Not a regular file or directory: {path}")


def fingerprint(path, *, normalize=False):
    entry = kind(path)
    if entry is None:
        return None
    if entry != "directory":
        raise UnsafePath(f"Skill path is not a directory: {path}")
    digest = hashlib.sha256()

    def visit(folder):
        for child in sorted(folder.iterdir()):
            entry = kind(child)
            digest.update(os.fsencode(child.relative_to(path).as_posix()) + b"\0")
            if entry == "directory":
                digest.update(b"d\0")
                visit(child)
            elif entry == "file":
                mode = b"x" if os.name != "nt" and child.stat().st_mode & 0o111 else b"f"
                content_hash = hashlib.sha256()
                if normalize:
                    content = child.read_bytes()
                    content_hash.update(content if b"\0" in content else content.replace(b"\r\n", b"\n"))
                else:
                    with child.open("rb") as source:
                        for chunk in iter(lambda: source.read(65536), b""):
                            content_hash.update(chunk)
                digest.update(mode + content_hash.digest())
            else:
                raise UnsafePath(f"File disappeared while verifying: {child}")

    visit(path)
    return digest.hexdigest()


def git(*args):
    return subprocess.run(["git", *map(str, args)], check=True, capture_output=True, text=True).stdout.strip()


def fetch_release(work):
    checkout = work / "source"
    archive = work / "skills.zip"
    git("clone", "--quiet", "--depth=1", "--no-checkout", "--branch", "main", SOURCE, checkout)
    commit = git("-C", checkout, "rev-parse", "HEAD")
    git("-C", checkout, "cat-file", "-e", f"{commit}:.pstack-portable-base")
    git("-C", checkout, "archive", "--format=zip", f"--output={archive}", commit, "skills/")
    with zipfile.ZipFile(archive) as package:
        for item in package.infolist():
            parts = item.filename.removesuffix("/").split("/")
            if parts[0] != "skills" or any(
                not part or part in {".", ".."} or part.casefold() == ".git"
                or part.endswith((".", " ")) or PureWindowsPath(part).is_reserved()
                or re.search(r'[\\:<>|?*"\x00-\x1f]', part) for part in parts
            ):
                raise UnsafePath(f"Unsafe archive path: {item.filename}")
            mode = item.external_attr >> 16
            if stat.S_IFMT(mode) not in (0, stat.S_IFDIR, stat.S_IFREG):
                raise UnsafePath(f"Not a normal archive entry: {item.filename}")
            target = work.joinpath(*parts)
            if item.is_dir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                with package.open(item) as source, target.open("xb") as output:
                    shutil.copyfileobj(source, output)
                if mode & 0o111:
                    target.chmod(0o755)
    return commit, work / "skills"


def load_state(path):
    entry = kind(path)
    if entry is None:
        return {}, None
    if entry != "file":
        raise UnsafePath(f"Invalid state path: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("source") != SOURCE or data.get("version") != 1:
        raise ValueError(f"Unrecognized updater state: {path}")
    owned = data.get("skills")
    if not isinstance(owned, dict) or not all(
        NAME.fullmatch(name) and isinstance(value, str) and HASH.fullmatch(value)
        for name, value in owned.items()
    ):
        raise ValueError(f"Invalid owned skill list: {path}")
    return owned, data


@dataclass(frozen=True)
class Change:
    name: str
    before: str | None
    after: str | None

    @property
    def action(self):
        if self.after is None:
            return "Prune"
        return "Update" if self.before is not None else "Install"


def sync(root, snapshot, commit, work, *, adopt=False, dry_run=False):
    skills, state = root / "skills", root / STATE
    if kind(skills) not in (None, "directory"):
        raise UnsafePath(f"Invalid skills directory: {skills}")
    wanted = {}
    for path in snapshot.iterdir():
        if not NAME.fullmatch(path.name) or kind(path) != "directory" or kind(path / "SKILL.md") != "file":
            raise ValueError(f"Invalid skill in portable release: {path.name}")
        wanted[path.name] = fingerprint(path)
    if "poteto-mode" not in wanted:
        raise ValueError("Portable release is missing poteto-mode; nothing was changed.")

    owned, previous_state = load_state(state)
    retained = dict(owned)
    changes = []
    conflicts = []
    for name in sorted(owned.keys() | wanted.keys()):
        destination = skills / name
        expected, desired = owned.get(name), wanted.get(name)
        try:
            actual = fingerprint(destination)
            if actual is not None and actual != expected:
                if expected is None and adopt and desired is not None and (
                    actual == desired or fingerprint(destination, normalize=True)
                    == fingerprint(snapshot / name, normalize=True)
                ):
                    print(f"Adopt: {name}")
                    retained[name] = actual
                    continue
                reason = "locally modified" if expected else "already exists; not managed by this updater"
                conflicts.append(f"{name} ({reason})")
                continue
            if actual is not None and desired is not None and actual != desired and (
                fingerprint(destination, normalize=True) == fingerprint(snapshot / name, normalize=True)
            ):
                retained[name] = actual
                continue
        except UnsafePath as error:
            conflicts.append(f"{name} ({error})")
            continue
        if actual != desired:
            changes.append(Change(name, actual, desired))
        if desired is None:
            retained.pop(name, None)
        else:
            retained[name] = desired

    print(f"Portable commit: {commit}")
    for change in changes:
        print(f"{change.action}: {change.name}")
    for conflict in conflicts:
        print(f"Preserve: {conflict}", file=sys.stderr)
    next_state = {"version": 1, "source": SOURCE, "commit": commit, "skills": retained}
    if dry_run:
        print("Dry run: no installed skills or state changed.")
    elif changes or ((retained or previous_state is not None) and next_state != previous_state):
        apply(root, skills, state, snapshot, work, changes, next_state)
    if not changes and not conflicts:
        print("No skill files need changing.")
    return 1 if conflicts else 0


def apply(root, skills, state, snapshot, work, changes, next_state):
    backup = None
    if kind(state) == "file" or any(change.before for change in changes):
        backups = root / "backups"
        if kind(backups) not in (None, "directory"):
            raise UnsafePath(f"Invalid backup directory: {backups}")
        backups.mkdir(exist_ok=True)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        backup = Path(tempfile.mkdtemp(prefix=f"pstack-mirrors-{stamp}-", dir=backups))
        if kind(state) == "file":
            shutil.copy2(state, backup / STATE)
        print(f"Backup: {backup}")

    replacement_state = work / STATE
    replacement_state.write_text(json.dumps(next_state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    skills.mkdir(exist_ok=True)
    moved, installed = [], []
    try:
        for change in changes:
            destination = skills / change.name
            if fingerprint(destination) != change.before:
                raise ValueError(f"Skill changed during update: {destination}")
            if change.before is not None:
                saved = backup / change.name
                os.replace(destination, saved)
                moved.append((saved, destination))
                if fingerprint(saved) != change.before:
                    raise ValueError(f"Skill changed during backup: {destination}")
            if change.after is not None:
                source = snapshot / change.name
                os.replace(source, destination)
                installed.append((destination, source))
                if fingerprint(destination) != change.after:
                    raise ValueError(f"Installed skill failed verification: {destination}")
        os.replace(replacement_state, state)
    except BaseException:
        for destination, source in reversed(installed):
            os.replace(destination, source)
        for saved, destination in reversed(moved):
            os.replace(saved, destination)
        raise


@contextmanager
def update_lock(root):
    root.mkdir(parents=True, exist_ok=True)
    path = root / ".pstack-mirrors-global.lock"
    try:
        lock = path.open("x", encoding="utf-8")
    except FileExistsError as error:
        raise ValueError(f"An updater is running or left a lock at {path}. Inspect it before retrying.") from error
    try:
        with lock:
            lock.write(f"{os.getpid()}\n")
        yield
    finally:
        path.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Preview without modifying the install or its state.")
    parser.add_argument("--adopt-existing", action="store_true", help="Track existing skills only if they match the portable release.")
    parser.add_argument("--agents-dir", type=Path, default=Path.home() / ".agents", help="Override the global .agents directory.")
    args = parser.parse_args()
    root = args.agents_dir.expanduser().absolute()
    try:
        if kind(root) not in (None, "directory"):
            raise UnsafePath(f"Invalid agents directory: {root}")
        with nullcontext() if args.dry_run else update_lock(root):
            with tempfile.TemporaryDirectory(prefix="pstack-global-", dir=None if args.dry_run else root) as directory:
                work = Path(directory)
                commit, snapshot = fetch_release(work)
                return sync(root, snapshot, commit, work, adopt=args.adopt_existing, dry_run=args.dry_run)
    except subprocess.CalledProcessError as error:
        print(f"Git failed: {(error.stderr or str(error)).strip()}", file=sys.stderr)
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        print(error, file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
