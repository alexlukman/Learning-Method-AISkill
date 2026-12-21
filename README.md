# Learning Method AI Skills (Universal Multi-Agent Edition + Interactive Artifacts UI)

A universal, multi-agent remake of [Learning-Method-AISkill](https://github.com/alexlukman/Learning-Method-AISkill) that turns **any AI coding or chat agent** (not only Claude) into an evidence-based university STEM tutor **and** gives every agent the ability to build **Claude-Artifacts-style interactive HTML/SVG/Canvas learning UIs** completely offline.

## What changed in this universal remake

1. **Works with 10+ AI agents out of the box (no Claude lock-in):**
   - Canonical skills live in `skills/` following the open Agent Skills format (`SKILL.md` + `references/`).
   - Ships with native entry points for **Google Antigravity** (`.agents/skills.json`, `plugin.json`, `GEMINI.md`), **OpenAI Codex** (`AGENTS.md`), **Gemini CLI** (`GEMINI.md`), **Cursor** (`.cursor/rules/learning-method.mdc`), **GitHub Copilot** (`.github/copilot-instructions.md`), **Windsurf**, **Cline / Roo Code**, **OpenCode**, and **Claude Code** (`CLAUDE.md`).
   - Includes `scripts/install.py` to install or symlink skills into any agent's project or global folder, plus `--export-prompt` for web chat agents without filesystem skills (ChatGPT, Gemini Web, DeepSeek, Poe, Open WebUI, LM Studio).
2. **Claude-Artifacts-style interactive UI on EVERY AI agent:**
   - **New `interactive-artifact-ui` skill** (`skills/interactive-artifact-ui/`): teaches any model how to create interactive, responsive, light/dark, offline-first HTML artifacts.
   - **Zero-CDN Artifact Compiler (`scripts/build_artifact.py`)**: compiles a Python-verified JSON lesson spec into a single self-contained `.html` artifact with a built-in offline TeX-to-HTML/SVG math renderer, FLIP equation morphing, SVG pointers and substitution arrows, synced plots/transforms/memory traces, step puzzles with error-coded non-leaking hints, live-slider Explore Lab, lined Notebook page, and unaided Quiz. Never hangs at `0:00 / 0:00` offline or in strict CSP artifact iframes.
   - **Local Claude-Style Artifact Studio (`scripts/artifact_studio.py`)**: zero-dependency Python workbench (`http://127.0.0.1:4173`) that gives any terminal or IDE agent a live auto-reloading Artifacts pane with **Preview / Split / Code** views, **Desktop / 768px / 390px Phone** viewport frames, **Light / Dark** theme sync, **Copy HTML**, **Download**, and a searchable lesson sidebar.

## Repository layout

```text
skills/                                # Canonical Agent Skills (single source of truth)
  learning-coach-core/                 # Shared tutoring engine, modes, delivery matrix, annotate_photo.py, examples
  interactive-artifact-ui/             # Universal Claude-Artifacts-style interactive UI skill
  calculus-coach/                      # Limits, derivatives, integrals, series, multivariable
  linear-algebra-coach/                # Systems, subspaces, orthogonality, eigenvalues, SVD
  programming-coach/                   # Python, C, C++, Java: memory, data structures, debugging
  physics-coach/                       # Mechanics, waves, thermodynamics, E&M, circuits
  math-coach/                          # ODEs, discrete math and proofs, probability and statistics
  chemistry-coach/                     # General chemistry, equilibrium, thermochemistry, intro organic
  mechanical-engineering-coach/        # Statics, dynamics, mechanics of materials, thermo, fluids, heat transfer
  electrical-engineering-coach/        # Circuits, transients, op-amps, devices, digital logic, signals
  biomedical-engineering-coach/        # Physiology for engineers, biomechanics, biofluids, bioelectricity
scripts/
  install.py                           # Multi-agent skill installer and single-prompt exporter
  build_artifact.py                    # Verified JSON -> offline-first HTML Artifact compiler
  artifact_studio.py                   # Local Claude-Artifacts-style live browser workbench
AGENTS.md  GEMINI.md  CLAUDE.md        # Zero-install root entry points
plugin.json                            # Native Antigravity plugin manifest
.agents/skills.json                    # Antigravity workspace skill auto-discovery
.cursor/rules/learning-method.mdc      # Native Cursor rule
.github/copilot-instructions.md        # Native GitHub Copilot instructions
evals/                                 # Scenarios, rubric, validate_repo.py, verify_examples.py
lessons/                               # Generated HTML artifacts & JSON specs (git-ignored)
learning-record/                       # Personal progress notes & profile (git-ignored)
```

## Quick start by AI agent

### Option 1: Open directly in your agent (zero install)

Clone this repository and open it in **Antigravity**, **Codex**, **Cursor**, **Windsurf**, **Gemini CLI**, **GitHub Copilot**, **Cline**, **OpenCode**, or **Claude Code**. Root discovery files (`AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `.agents/skills.json`, `.cursor/rules/`, `.github/copilot-instructions.md`) activate the skills automatically.

### Option 2: Install into any agent (project or global)

```bash
# See all supported agents and target directories
python3 scripts/install.py --list

# Install globally for your favorite agent(s)
python3 scripts/install.py --agent antigravity --scope global
python3 scripts/install.py --agent codex --scope global
python3 scripts/install.py --agent cursor --scope global
python3 scripts/install.py --agent gemini --scope global
python3 scripts/install.py --agent claude --scope global
python3 scripts/install.py --agent windsurf --scope global
python3 scripts/install.py --agent copilot --scope global
python3 scripts/install.py --agent cline --scope global
python3 scripts/install.py --agent opencode --scope global

# Or install into another project folder for multiple agents at once
python3 scripts/install.py --agent all --scope project --project-dir /path/to/your/repo
```

### Option 3: Web chat agents (ChatGPT, Gemini Web, DeepSeek, Poe, Open WebUI)

Export a single copy-paste system prompt bundling `learning-coach-core`, `interactive-artifact-ui`, and an optional subject coach:

```bash
python3 scripts/install.py --export-prompt learning-method-prompt.md --subject calculus-coach
```

## Using the Claude-Artifacts-style UI on any agent

### 1. Start the local Artifact Studio (for CLI & IDE agents)

```bash
python3 scripts/artifact_studio.py --dir lessons --port 4173 --open
```

The Studio opens immediately with the built-in offline **Calculus Ultra Artifact** demo (`Product Rule on x^2 sin(x)`), and watches `lessons/` live. Whenever your AI agent compiles or updates an `.html` file in `lessons/`, the Studio detects it within ~1 second and hot-reloads it into the preview pane.

### 2. Compile a verified lesson spec into an Artifact

```bash
python3 scripts/build_artifact.py skills/learning-coach-core/examples/calculus-ultra-artifact.json -o lessons/product-rule.html
```

### 3. Native Artifact hosts (Antigravity, Claude Web/Desktop, ChatGPT Canvas)

When running inside a host that already has a built-in HTML Artifact pane (such as **Antigravity HTML Artifacts** or **Claude Artifacts**), the agent follows `skills/learning-coach-core/references/artifact-delivery.md` and publishes the self-contained, zero-CDN HTML directly in the host's Artifact pane.

## Learning modes: Normal, Widget, Ultra

Every subject coach teaches in three modes (ask by name, or the tutor asks once):

| Feature | Normal | Widget | Ultra |
|---|---|---|---|
| Goal | read and fix | watch and understand | prove you can do it |
| Delivery | in chat | self-contained interactive artifact | split-view interactive artifact workbench |
| Moving algebra (FLIP morph, strike-out, rule shelf, pointers) | no | yes | yes |
| Synced visual (graph + tangent, linear transform, memory trace, bar ledger, SVG) | table at most | yes | yes |
| "Pick the next step" puzzles (error-coded non-leaking hints) | no | no | yes |
| Live-slider Explore Lab + preset cases | no | no | yes |
| Lined Notebook markup page | no | last chapter | full notebook tab |
| Plug-back check + unaided Quiz + "Copy Learning Record Summary" | check numbers | answer check | yes |

## Verification checks you can run

```bash
python3 evals/validate_repo.py     # skills, frontmatter, links, adapters, artifact compiler, studio smoke test, installer, dash check
python3 evals/verify_examples.py   # verifies 50+ STEM math/code examples + Ultra demo numbers (needs sympy; gcc/javac optional)
```

## Evidence honesty & limitations

- All pedagogical evidence levels (**A** direct, **B** transferable, **C** general learning science, **D** design hypothesis) and citation caveats are preserved faithfully in `skills/learning-coach-core/references/research-evidence.md`.
- No live student study has been run on this multi-agent skill suite.
- Conversation does not replace laboratories, workshops, licensed engineering review, or clinical care.

## Credit

- Remade for multi-agent compatibility and offline Claude-Artifacts-style interactive UI from [Learning-Method-AISkill](https://github.com/alexlukman/Learning-Method-AISkill) by [@alexlukman](https://github.com/alexlukman).
- The three-mode design (Normal, Widget, Ultra), animation pacing, photo-marking script (`scripts/annotate_photo.py`), and three reference demos in `skills/learning-coach-core/examples/` come from **Teach Me Anything** by Kenzie ([@MyBoyAKS](https://github.com/MyBoyAKS), https://github.com/MyBoyAKS/Teach-Me-Anything), with documents under CC BY 4.0 and code under the MIT License (`skills/learning-coach-core/examples/LICENSE-CODE-MIT.txt`).
