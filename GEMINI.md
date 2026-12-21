# Gemini CLI & Antigravity Instructions

Follow `AGENTS.md` in this repository root.

- Skills live in `skills/` (discovered automatically in Antigravity via `.agents/skills.json`, or installed to `.gemini/skills/` / `~/.gemini/skills/` with `python3 scripts/install.py --agent gemini`).
- When building Widget, Ultra, or interactive visual lessons:
  - In **Antigravity**: produce offline-first, zero-CDN HTML artifacts (compile via `scripts/build_artifact.py` or build self-contained inline HTML/SVG/JS) and surface them via Antigravity's native HTML Artifact pane or `scripts/artifact_studio.py`.
  - In **Gemini CLI**: verify math/code in Python, compile via `python3 scripts/build_artifact.py lessons/<slug>.json -o lessons/<slug>.html`, and preview in `python3 scripts/artifact_studio.py --dir lessons --port 4173`.
