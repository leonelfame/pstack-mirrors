# Install pstack for your harness

Clone [`leonelfame/pstack-mirrors`](https://github.com/leonelfame/pstack-mirrors) with a GitHub account that has access. Use the top-level `skills/`, not `pstack/skills/`. The first is the portable package; the latter is the unmodified Cursor source.

Copy each complete `<name>` directory from `skills/` into your harness's skills directory, including its playbooks, references, scripts, and any `agents/openai.yaml`. For `poteto-mode`, install the whole set so other bundled skills resolve. Replace an existing pstack installation as a set after backing it up; do not overlay old and new files or copy unrelated global skills. Keep local model settings separate.

| Harness | Skills location / install choice | Start |
| --- | --- | --- |
| Codex | `~/.agents/skills` or project `.agents/skills` | `$poteto-mode` |
| OMP | Reuse the same `~/.agents/skills` if the Agents source is enabled, or add the clone's `skills/` directory to `skills.customDirectories` | `/skill:poteto-mode` |
| Claude Code | Copy to `~/.claude/skills` or project `.claude/skills` | `/poteto-mode` |
| Antigravity | Copy to project `.agents/skills` or `~/.gemini/config/skills`; see the [Antigravity adapter](../docs/harness/antigravity.md) for tool mappings | `/poteto-mode` for standalone skills |
| Cursor | Use the [official plugin](https://github.com/cursor/plugins/tree/main/pstack) when you want Cursor-native features | `/poteto-mode` |

Use only one installation source per harness. Codex and OMP can share the same physical `~/.agents/skills` directory. For OMP specifically, use its `task` tool for delegated work and `todo` for the playbook checklist; use its browser or PTY for real UI/CLI checks. Keep Cursor-only actions such as Bugbot and Cursor Automations out of a workflow unless that harness actually provides them. The package can load without those tools; work that needs them still requires a supported equivalent.

To update a copy, pull the clone and replace only the pstack set again. If OMP points `skills.customDirectories` directly at the clone, pull and start a new session instead of copying. GitHub sync does not edit files on your machine. An existing `update-pstack` skill that points to `backnotprop/pstack` still uses that source; do not use it to update this installation unchanged.
