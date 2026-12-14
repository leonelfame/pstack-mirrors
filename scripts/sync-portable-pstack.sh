#!/usr/bin/env bash
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"
base=${1:-HEAD}
base=$(git rev-parse "$base^{commit}")
marker=.pstack-portable-base
parts=(.cursor-plugin .gitignore LICENSE agents assets automations docs plugin.json skills)
project_tree() { git ls-tree -z "$1" -- "${parts[@]}" | git mktree -z; }
head_tree=$(git rev-parse "$base:pstack")
new=$(project_tree "$head_tree")

if git cat-file -e "$base:$marker" 2>/dev/null; then
  previous=$(git show "$base:$marker")
  if [[ "$previous" == "$head_tree" ]]; then
    printf 'Portable pstack already matches the current official baseline.\n' >&2
    exit 0
  fi
  ours=$(project_tree "$base")
else
  # The original portable snapshot and the exact official tree it was based on.
  previous=defc4895e1ba72b7192d051a9560ee9d0c6ad363
  seed=dc4938dcef15a2b1417cc5457a2e3a5b1bdade37
  [[ -z "$(git ls-tree "$base" -- "${parts[@]}")" ]] || {
    printf 'Portable paths already exist without a baseline; refusing to replace them.\n' >&2
    exit 1
  }
  ours=$(project_tree "$seed")
fi

old=$(project_tree "$previous")
if ! portable=$(git merge-tree --write-tree --merge-base="$old" "$ours" "$new"); then
  printf 'Portable adaptations conflict with the official update. Keeping the previous portable package.\n%s\n' "$portable" >&2
  exit 1
fi
portable=${portable%%$'\n'*}
git cat-file -e "$portable:skills/poteto-mode/SKILL.md"

scratch=$(mktemp -d "$(git rev-parse --absolute-git-dir)/pstack-portable.XXXXXXXX")
export GIT_INDEX_FILE="$scratch/index"
trap 'rm -f "$GIT_INDEX_FILE"; rmdir "$scratch"' EXIT
git read-tree "$base"
git ls-files -z -- "${parts[@]}" | git update-index --force-remove -z --stdin
git read-tree --prefix= "$portable"

# Translate explicit-only skill metadata without replacing a hand-authored config.
policy_mark='# Written by mirror-assets/codex-policy.py from disable-model-invocation in SKILL.md. Do not edit.'
policy=$(printf '%s\npolicy:\n  allow_implicit_invocation: false\n' "$policy_mark" | git hash-object -w --stdin)
while IFS= read -r name; do
  [[ "$name" =~ ^[a-z0-9-]+$ ]] || continue
  descriptor="skills/$name/SKILL.md"
  config="skills/$name/agents/openai.yaml"
  current=$(git rev-parse --verify "$portable:$config" 2>/dev/null || true)
  if git cat-file -e "$portable:$descriptor" 2>/dev/null && git show "$portable:$descriptor" | awk '
    { sub(/\r$/, "") }
    NR == 1 && $0 != "---" { exit }
    NR > 1 && $0 == "---" { exit }
    /^disable-model-invocation:[[:blank:]]*true[[:blank:]]*$/ { explicit = 1 }
    END { exit !explicit }
  '; then
    if [[ -z "$current" ]]; then
      git update-index --add --cacheinfo "100644,$policy,$config"
    fi
  elif [[ "$current" == "$policy" ]]; then
    git update-index --force-remove -- "$config"
  fi
done < <(git ls-tree --name-only "$portable:skills")

blob=$(printf '%s\n' "$head_tree" | git hash-object -w --stdin)
git update-index --add --cacheinfo "100644,$blob,$marker"
tree=$(git write-tree)
git commit-tree "$tree" -p "$base" -m 'chore: sync portable pstack skills' \
  -m "Official pstack tree: $head_tree"
