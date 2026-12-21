---
name: interactive-artifact-ui
description: Universal Claude-Artifacts-style interactive UI builder for any AI agent (Antigravity, Codex, Gemini CLI, Cursor, Windsurf, Copilot, Cline, OpenCode, Claude Code, and web chat). Builds offline-first, zero-CDN, single-file HTML/SVG/Canvas interactive artifacts including equation-morph video players, split-view labs, step puzzles, lined notebooks, simulations, and quizzes, and pairs with the local Artifact Studio workbench when the host lacks a native artifact pane.
---

# Interactive Artifact UI (Universal Cross-Agent Skill)

This skill enables **any** AI agent to produce polished, self-contained, Claude-Artifacts-style interactive user interfaces, regardless of whether the host has a built-in Artifacts panel.

## Core principles

1. **Single-file, offline-first, zero-CDN.** Every artifact is one self-contained `.html` file with inline CSS, inline JS, and inline SVG/Canvas. Never require external CDNs (`cdn.jsdelivr.net`, `unpkg.com`, `fonts.googleapis.com`) to render content, math, or interactivity.
2. **Verify data before rendering.** Compute all numbers, formulas, datasets, and quiz answers in code before writing the artifact. Never invent data or type unverified calculations by hand.
3. **Adaptive light and dark themes.** Style every surface, text element, border, and SVG/Canvas drawing using semantic CSS custom properties with `prefers-color-scheme: dark` and a user-facing theme toggle (`data-theme="light" | "dark"`). Never use color alone to convey meaning; pair colors with labels, icons, or shapes.
4. **Phone-first responsive layout.** Every artifact must work cleanly from `390px` (mobile) up to wide desktop screens, with `44px` minimum tap targets, zero horizontal page overflow, and split-view layouts that stack naturally on small viewports.
5. **Respect reduced motion.** Honor `prefers-reduced-motion: reduce` and include an in-page step-mode toggle so users can step through frames statically without animation.
6. **Accessible and interactive.** Use semantic HTML, keyboard shortcuts (`Space` play/pause, `ArrowLeft`/`ArrowRight` step), clear focus rings, and interactive feedback that never leaks puzzle answers prematurely.

## Choose the right build path

### Path A: Structured Compiler (recommended whenever shell + Python are available)

Instead of hand-coding hundreds of lines of brittle FLIP animation JavaScript from scratch, write a verified JSON spec and compile it with the repository's zero-dependency compiler:

```bash
python3 scripts/build_artifact.py lessons/<slug>.json -o lessons/<slug>.html
```

This guarantees:
- Smooth FLIP equation morphing (slide, cross-fade, red strike-out, rule-shelf fly-in, final-answer badge).
- Built-in offline TeX-to-HTML/SVG math rendering (fractions, roots, superscripts, subscripts, Greek letters, integrals, sums, vectors, operators).
- Auto-measured SVG pointer boxes and curved substitution arrows.
- Synced parametric SVG visuals (`function_plot`, `linear_transform`, `memory_trace`, `diagram_svg`, `bar_ledger`).
- Full Widget player (scrubber, chapter ticks, 0.5x/0.75x/1x/1.5x speed, reduced-motion static stepper).
- Full Ultra workbench tabs (interactive step puzzles with non-leaking hints and error codes, live-slider Explore Lab with preset gallery, lined Notebook markup page, plug-back check + unaided Quiz with "Copy Learning Record Summary").

See `references/json-schema-guide.md` for the full schema and working templates.

### Path B: Custom Self-Contained HTML Artifact (general interactive UI or no-shell agents)

When creating a bespoke interactive UI (custom simulation, interactive diagram, algorithm visualizer, data explorer, calculator, or interactive explainer) or running in a chat agent without shell tools, write a single self-contained `.html` file following `references/artifact-architecture.md`.

## Delivering the Artifact UI to the user

Match your delivery method to the current agent host (full matrix in `../learning-coach-core/references/artifact-delivery.md`):

- **Host has native HTML Artifacts** (Antigravity HTML Artifacts, Claude Artifacts, Open WebUI Artifacts, ChatGPT Canvas): publish the self-contained `.html` directly through the host's native artifact mechanism.
- **Host is a CLI or IDE agent without a native artifact pane** (Codex, Gemini CLI, Claude Code, Cursor, Windsurf, Copilot, Cline, Roo Code, OpenCode):
  1. Write or compile the artifact to `lessons/<slug>.html`.
  2. Start (or keep running) the local Claude-Artifacts-style browser workbench:
     ```bash
     python3 scripts/artifact_studio.py --dir lessons --port 4173
     ```
  3. Tell the user the exact URL (`http://127.0.0.1:4173`) and filename (`lessons/<slug>.html`). The workbench automatically detects new or updated files, renders them live with **Preview / Split / Code** modes, **Desktop / Tablet / Phone (390px)** viewports, **Light / Dark** theme switching, and one-click HTML copy/download.

## Quality checklist before presenting an artifact

1. Opens cleanly with zero network requests and zero console errors.
2. Every number, label, graph point, and quiz key matches verified computations.
3. Scrubbing timelines, dragging sliders, clicking puzzle options, and switching tabs all work smoothly without desync.
4. Renders cleanly at `390px` width and in both light and dark themes.
5. If used for tutoring with `learning-coach-core`, puzzle hints never leak the answer and the student finishes with an unaided action.

## Load references only when needed

| When | Read |
|---|---|
| Compiling Widget, Ultra, or Interactive Explainer specs with `build_artifact.py` | `references/json-schema-guide.md` |
| Writing a custom self-contained HTML/SVG/Canvas artifact from scratch | `references/artifact-architecture.md` |
| Checking exact host delivery commands across 10+ AI agents | `../learning-coach-core/references/artifact-delivery.md` |
| Checking STEM tutoring pedagogy and timing rules | `../learning-coach-core/references/widget-page-spec.md` |
