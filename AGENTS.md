# Learning Method Skills (Universal Multi-Agent Guide)

This repository provides a cross-agent STEM tutoring engine (`skills/learning-coach-core/`), nine university subject coaches (`skills/*-coach/`), and a universal Claude-Artifacts-style interactive UI builder (`skills/interactive-artifact-ui/`).

## How any AI agent should use this repository

1. **Always load the shared core first:** read `skills/learning-coach-core/SKILL.md` before tutoring, quizzing, or coaching on any topic.
2. **Load the matching subject coach:** read `skills/<subject>-coach/SKILL.md` (calculus, linear algebra, programming, physics, math, chemistry, mechanical engineering, electrical engineering, or biomedical engineering). Load files inside `references/` only when needed (progressive disclosure).
3. **Never dump answers:** follow the objective-first diagnostic, five-level hint ladder, error-code classification, verification-before-showing rule, and unaided follow-up check.
4. **Deliver Claude-Artifacts-style interactive UIs on ANY agent:**
   - Load `skills/interactive-artifact-ui/SKILL.md` and `skills/learning-coach-core/references/artifact-delivery.md` whenever the user asks for **Widget**, **Ultra**, or an interactive visual artifact.
   - Always verify every number, symbolic result, and code output in Python first.
   - Compile verified JSON specs into 100% offline-first, zero-CDN `.html` artifacts with:
     ```bash
     python3 scripts/build_artifact.py lessons/<slug>.json -o lessons/<slug>.html
     ```
   - If your host has native HTML Artifacts (Antigravity HTML Artifacts, Claude Artifacts, ChatGPT Canvas), publish the self-contained `.html` natively.
   - If your host is a terminal or IDE agent without a native artifact pane (Codex, Gemini CLI, Claude Code, Cursor, Windsurf, Copilot, Cline, OpenCode), start or refresh the local workbench:
     ```bash
     python3 scripts/artifact_studio.py --dir lessons --port 4173
     ```
5. **Keep student data private:** write learner profiles and progress logs only to `learning-record/` and generated HTML pages to `lessons/` (both are git-ignored).
