# Claude Code Instructions

Follow `AGENTS.md` in this repository root.

- Canonical skills live in `skills/`. To install them into `.claude/skills/` (project) or `~/.claude/skills/` (global), run:
  ```bash
  python3 scripts/install.py --agent claude --scope project
  ```
- For Widget and Ultra interactive lessons in Claude Code (CLI), compile verified JSON specs with `python3 scripts/build_artifact.py` into `lessons/<slug>.html` and preview them live in `python3 scripts/artifact_studio.py`.
- In Claude Web / Desktop, emit the self-contained offline HTML directly as a Claude Artifact.
