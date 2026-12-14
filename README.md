# pstack-mirrors

Install pstack across coding agents without giving up direct updates from [Cursor's official pstack source](https://github.com/cursor/plugins/tree/main/pstack).

- **[`skills/`](skills/)** is the portable package to install, with skill metadata and mappings for multiple agents.
- **[`pstack/`](pstack/)** is the unmodified official snapshot, including its [license](pstack/LICENSE).

## Quick start

Install the entire pack so `poteto-mode` can call its supporting skills. This command installs at user scope and lets you choose the target agents:

```powershell
npx skills add leonelfame/pstack-mirrors -g --skill '*'
```

Add `-a codex` to target only Codex. If GitHub requires authentication, use a Git account with access to the repository.

| Agent | Start pstack |
| --- | --- |
| Codex | `$poteto-mode` |
| OMP | `/skill:poteto-mode` · Reuse the Codex install in `~/.agents/skills` with the Agents source enabled. |
| Claude Code | `/poteto-mode` |
| Antigravity | `/poteto-mode` when installed as standalone skills |

See the [installation guide](harness/install.md) for per-agent setup and the [Thai pstack guide](pstack%20guide.md) for workflows and examples.

## Keep a global install up to date

For Codex and OMP, the [global updater](scripts/update-global.py) adds and updates portable skills and moves skills no longer shipped to a backup. It only prunes skills it tracks whose local files are unchanged. Other skills and model settings are left alone.

Run these commands from a local clone with Git and Python 3.10 or later:

```powershell
python scripts/update-global.py --dry-run
python scripts/update-global.py
```

Already installed pstack? Follow the [adoption instructions](harness/install.md#global-updates-for-codex-and-omp) before switching to this updater.

## Upstream sync

The [sync workflow](https://github.com/leonelfame/pstack-mirrors/actions/workflows/sync-official-pstack.yml) checks Cursor's repository daily at **02:23 UTC** and can also run on demand. It updates `pstack/` first, then applies upstream changes to the portable package. If a change conflicts with portable compatibility files, the workflow reports the conflict and keeps the last working portable package. The official snapshot still updates.

GitHub sync updates this repository, not the skills installed on your machine.
