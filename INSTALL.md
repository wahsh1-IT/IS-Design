# Installation guide

IS Design uses the open Agent Skills folder format: one folder per skill, containing `SKILL.md` plus optional references. The skill content is not tied to a single model vendor. Agent products differ mainly in the folder where they discover skills and in how they invoke them.

## Included discovery folders

This repository ships the same skill set in these locations:

- `.agents/skills/` — shared convention used by Codex and several other agents; also discovered by OpenCode.
- `.claude/skills/` — Claude Code.
- `.opencode/skills/` — OpenCode-native location.

The copies are intentionally identical. Keep them synchronized when contributing.

## Other compatible agents

For clients that support Agent Skills but use a different discovery path, copy the skill folders from `.agents/skills/` into that client's documented skills directory. Common project paths include `.github/skills/` (GitHub Copilot), `.cursor/skills/` (Cursor), and `.gemini/skills/` (Gemini CLI); verify the current product documentation because discovery behavior can change.

## Install into another project

Python 3 is sufficient; no third-party packages are required. From the repository root:

```bash
python scripts/install_skills.py /path/to/your/project --agents agents claude opencode
```

On Windows PowerShell:

```powershell
python .\scripts\install_skills.py "D:\Projects\MySystem" --agents agents claude opencode
```

To install into the current project only for Codex/OpenCode-compatible `.agents/skills` discovery:

```bash
python scripts/install_skills.py . --agents agents
```

## Use

Ask your agent to use `is-design-engineer` for a complete engagement, or a specialist skill such as `forms-reports-design` for a focused task. Some agents support explicit skill invocation; others select skills from their descriptions. The skill instructions explain the routing workflow.

## Validate

```bash
python scripts/validate_project.py
python -m unittest discover -s tests -v
```

No network access or paid service is required to install or validate the files. The AI agent itself may require its own application/model access.
