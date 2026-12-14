#!/usr/bin/env bash
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"
source_url=${1:-https://github.com/cursor/plugins.git}
legacy=dc4938dcef15a2b1417cc5457a2e3a5b1bdade37
base=$(git rev-parse HEAD)
git -c http.https://github.com/.extraheader= fetch --quiet --no-tags --depth=1 "$source_url" refs/heads/main
source_commit=$(git rev-parse FETCH_HEAD)
tree=$(git rev-parse "$source_commit:pstack")
git cat-file -e "$tree:skills/poteto-mode/SKILL.md"
git cat-file -e "$tree:LICENSE"

# Do not check out or execute upstream files. Work in a private Git index.
current=$(git rev-parse --verify "$base:pstack" 2>/dev/null || true)
if [[ "$current" == "$tree" ]]; then
  printf 'Official pstack unchanged (%s).\n' "$tree" >&2
  exit 0
fi

scratch=$(mktemp -d "$(git rev-parse --absolute-git-dir)/pstack-sync.XXXXXXXX")
export GIT_INDEX_FILE="$scratch/index"
trap 'rm -f "$GIT_INDEX_FILE"; rmdir "$scratch"' EXIT
git read-tree "$base"
if [[ -z "$current" ]]; then
  # One-time conversion. Refuse if any files from the old mirror have diverged.
  local_files=(
    ':(top,exclude)README.md'
    ':(top,exclude)pstack guide.md'
    ':(top,exclude)scripts/sync-official-pstack.sh'
    ':(top,exclude).github/workflows/sync-official-pstack.yml'
  )
  git diff --exit-code --quiet "$legacy" "$base" -- . "${local_files[@]}" || {
    printf 'Legacy mirror has unexpected changes; refusing to remove it.\n' >&2
    exit 1
  }
  git ls-files -z -- . "${local_files[@]}" | git update-index --force-remove -z --stdin
else
  git ls-files -z -- pstack/ | git update-index --force-remove -z --stdin
fi

git read-tree --prefix=pstack/ "$tree"
new_tree=$(git write-tree)
test "$(git rev-parse "$new_tree:pstack")" = "$tree"
git commit-tree "$new_tree" -p "$base" -m 'chore: sync official pstack' \
  -m "Source: https://github.com/cursor/plugins/tree/$source_commit/pstack"
