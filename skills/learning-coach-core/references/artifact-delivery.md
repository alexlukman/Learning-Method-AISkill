# Cross-Agent Artifact Delivery Matrix

This repository turns **any** AI agent (not only Claude) into a tutor capable of generating Claude-Artifacts-style interactive learning UIs (Widget video-player lessons, Ultra split-view workbenches, interactive labs, puzzles, and annotated notebooks).

## Golden rule: offline-first, zero-CDN, single-file HTML

Every interactive artifact produced by this skill suite MUST be a single, self-contained `.html` file with inline CSS, inline JavaScript, and inline SVG/Canvas.

Why this matters across agents:
- Many artifact hosts enforce strict Content Security Policies (CSP) that block public CDNs (`cdn.jsdelivr.net`, `fonts.googleapis.com`, `unpkg.com`).
- Relying on an external MathJax callback leaves pages frozen at `0:00 / 0:00` when offline or sandboxed.
- Using `scripts/build_artifact.py` (or the offline-first template in `../interactive-artifact-ui/references/artifact-architecture.md`) guarantees the page renders instantly in every browser, webview, and sandboxed iframe.

## Delivery paths by AI agent host

Choose the first delivery path that matches your host environment:

| Host / Agent | Native Artifact UI? | Recommended Delivery Workflow |
|---|---|---|
| **Antigravity** | Yes (HTML Artifacts / Generative UI) | Write the self-contained `.html` file as a standalone HTML Artifact (side pane) or embed compact single-control widgets inline; optionally also save to `lessons/<slug>.html` for the local workspace. Never depend on blocked external CDNs. |
| **Claude (Web / Desktop)** | Yes (Claude Artifacts) | Emit the self-contained `.html` directly as an HTML Artifact in the side pane. |
| **Claude Code (CLI)** | No (terminal) | Verify values in Python -> compile JSON via `python3 scripts/build_artifact.py` into `lessons/<slug>.html` -> serve live in the browser workbench with `python3 scripts/artifact_studio.py`. |
| **OpenAI Codex CLI** | No (terminal) | Verify values in Python -> compile JSON via `python3 scripts/build_artifact.py` into `lessons/<slug>.html` -> launch or refresh `python3 scripts/artifact_studio.py`. |
| **Gemini CLI** | No (terminal) | Verify values in Python -> compile JSON via `python3 scripts/build_artifact.py` into `lessons/<slug>.html` -> launch or refresh `python3 scripts/artifact_studio.py`. |
| **Cursor / Windsurf / VS Code (Copilot, Cline, Roo Code)** | IDE Preview / Browser | Compile via `python3 scripts/build_artifact.py` into `lessons/<slug>.html`. Open in the local **Artifact Studio** (`python3 scripts/artifact_studio.py`) or in the IDE Simple Browser / Live Preview pane for split-screen Preview + Code. |
| **OpenCode / Aider / Other CLI agents** | No (terminal) | Compile via `python3 scripts/build_artifact.py` into `lessons/<slug>.html` and view in `python3 scripts/artifact_studio.py` (`http://127.0.0.1:4173`). |
| **Web Chat without shell (ChatGPT, Gemini Web, DeepSeek, Poe, Open WebUI)** | Varies (Canvas / HTML preview / code block) | Follow `../interactive-artifact-ui/references/artifact-architecture.md` to emit a single self-contained offline `.html` file directly in the Canvas/Artifact panel or as a downloadable HTML code block. |

## Standard verified build workflow (agents with shell access)

1. **Compute and verify first (Core Rule 12).** Run a short Python script (using `sympy`, `math`, or compiled C/Java where relevant) to verify every numeric step, symbolic derivative/integral, matrix entry, plot coordinate, puzzle choice, and quiz answer.
2. **Write the lesson spec JSON.** Save the verified structure to `lessons/<slug>.json` following `../interactive-artifact-ui/references/json-schema-guide.md`.
3. **Compile to a Claude-style HTML Artifact.**
   ```bash
   python3 scripts/build_artifact.py lessons/<slug>.json -o lessons/<slug>.html
   ```
4. **Preview in the local Artifact Studio (if the host has no native artifact pane).**
   ```bash
   python3 scripts/artifact_studio.py --dir lessons --port 4173
   ```
   The Artifact Studio watches `lessons/` and auto-loads newly generated `.html` files into a Claude-Artifacts-style browser shell with Preview / Split / Code modes, Desktop / Tablet / Phone (390 px) viewport toggles, Light / Dark theme sync, and a lesson library sidebar.
5. **Close the learning loop.** Remind the student to try the unaided problem or quiz at the end, and invite them to click "Copy Learning Record Summary" inside the artifact to paste their results back into chat so you can update `learning-record/<subject>.md`.

## Fallback when no HTML or browser is available

If the user is in a plain-text environment with no browser or artifact viewer, switch cleanly to **Normal** mode (written step-by-step in chat), ask puzzles one at a time, wait for the student's attempt, and state clearly that interactive rendering was unavailable.
