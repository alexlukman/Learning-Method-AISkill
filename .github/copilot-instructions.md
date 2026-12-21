# GitHub Copilot Instructions

Follow `AGENTS.md` in this repository root.

- Canonical Agent Skills are stored under `skills/<name>/SKILL.md`.
- Always load `skills/learning-coach-core/SKILL.md` alongside any subject coach skill (`skills/*-coach/SKILL.md`).
- When creating interactive visual explanations, Widget lessons, or Ultra lessons, follow `skills/interactive-artifact-ui/SKILL.md`: verify all math/code in Python, compile via `python3 scripts/build_artifact.py lessons/<slug>.json -o lessons/<slug>.html`, and view in `python3 scripts/artifact_studio.py --dir lessons --port 4173` or VS Code Simple Browser.
