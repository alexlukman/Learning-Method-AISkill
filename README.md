# Learning Method Skills

A set of Agent Skills that turn Claude Code into a university STEM tutor built on learning-science findings. It is designed to make the student do the thinking: predict, attempt, explain, retrieve and transfer, with hints instead of answer dumps.

**Status: version 0.1, not live-tested.** The files were written and statically checked. No live model evaluation and no student study has been run. See [Limitations](#limitations) and `evals/evaluation-results.md`.

## What is in the repository

One shared core skill and nine subject skills.

| Skill | Covers |
|---|---|
| `learning-coach-core` | Shared engine: learning cycle, diagnostic start, hint ladder, mastery states, review log, anti-dependency rules, evidence notes |
| `calculus-coach` | Limits, derivatives, integrals, series, multivariable and vector calculus |
| `linear-algebra-coach` | Systems, subspaces, orthogonality, determinants, eigenvalues, SVD |
| `programming-coach` | Python, C, C++ and Java: syntax, memory, data structures, debugging |
| `physics-coach` | Mechanics, waves, thermodynamics, electricity and magnetism, circuits |
| `math-coach` | Ordinary differential equations, discrete mathematics and proofs, probability and statistics |
| `chemistry-coach` | General chemistry, equilibrium, thermochemistry, acids and bases, intro organic |
| `mechanical-engineering-coach` | Statics, dynamics, mechanics of materials, thermodynamics, fluids, heat transfer |
| `electrical-engineering-coach` | Circuits, transients, op-amps, devices, digital logic, signals and systems |
| `biomedical-engineering-coach` | Physiology for engineers, biomechanics, biofluids, bioelectricity, biosignals |

Each subject skill has `SKILL.md` plus a `references/` folder with `subject-pedagogy.md`, `misconception-library.md` and `worked-dialogues.md`. `programming-coach` also has `language-notes.md`. The core skill's references hold the teaching protocol, the assessment system, the spaced-review format and the research evidence.

```
.claude/skills/
  learning-coach-core/   SKILL.md + references/ (5 files)
  calculus-coach/        SKILL.md + references/ (3 files)
  linear-algebra-coach/  ...
  programming-coach/     ... + language-notes.md
  physics-coach/  math-coach/  chemistry-coach/
  mechanical-engineering-coach/  electrical-engineering-coach/  biomedical-engineering-coach/
evals/
  scenarios.md  evaluation-rubric.md  evaluation-results.md
  verify_examples.py  validate_repo.py
learning-record/         created on use, git-ignored (your progress notes)
```

## Installation

**Option 1, project use (recommended).** Clone the repository and open it in Claude Code. Skills in `.claude/skills/` load for that project.

```bash
git clone https://github.com/alexlukman/Learning-Method-Skill.git
cd Learning-Method-Skill
claude
```

**Option 2, all your projects.** Copy the skill folders into your personal skills folder.

```bash
cp -r .claude/skills/* ~/.claude/skills/
```

Always keep `learning-coach-core` next to any subject skill (its `references/` folder holds the mode specs too). Each subject skill tells Claude to load the core first.

## How to use it

Ask in plain language, for example:

- "Teach me eigenvalues. I know elimination."
- "Quiz me on integration techniques."
- "I'm stuck on this statics problem. Hints only."
- "Review what I got wrong last time."

The skills choose a level from your answers, give hints in five steps, and ask you for a short summary at the end of a session. Say "hints only" if you do not want the answer. If you want the full solution, ask: it will give it, then follow with a similar problem for you to try.

Progress notes are written to `learning-record/<subject>.md` in your working folder. That folder is git-ignored so your notes are not committed.

## Learning modes: Normal, Widget, Ultra

Every subject coach can teach in three modes. Say which one you want each time. If you do not, it asks.

| | Normal | Widget | Ultra |
|---|---|---|---|
| Goal | read and fix | watch and understand | prove you can do it |
| Where | in the chat | one published page like a short video | one bigger page |
| Moving algebra, pointers, synced picture | no | yes | yes |
| "Pick the next step" puzzles, explore lab, notebook page, quiz | no | no | yes |
| Length | quick read | 2 to 4 minutes | 5 to 8 minutes plus practice |

Widget and Ultra pages are built from numbers that were verified in code first, and they are meant to work on a phone and in dark mode. They fit calculus, linear algebra, physics and electrical engineering best. Programming, math, chemistry (calculations) and mechanical engineering are a good fit. Biomedical engineering is a partial fit, and descriptive material is better in Normal mode with retrieval practice. Each subject skill says what moves and what the picture shows. Specs: `.claude/skills/learning-coach-core/references/learning-modes.md` and `widget-page-spec.md`. Generated pages go to `lessons/` when the host cannot publish them (git-ignored).

A Widget is mostly watching, so it ends with a similar problem to do unaided. Send a photo of your handwritten work and the tutor marks it up like a teacher (red wrong, green fix, yellow could be better, tick correct), using `.claude/skills/learning-coach-core/scripts/annotate_photo.py` where it can run Python. A starter profile you can fill in is in `learner-profile.md`.

## How the skills fit together

1. A subject skill matches by its description and loads.
2. It loads `learning-coach-core` for the shared rules. Where they conflict, the subject skill decides subject content and the core decides learning-integrity rules.
3. Reference files load only when needed (progressive disclosure), which keeps each `SKILL.md` short.

## Evidence summary

Evidence levels used in the files: **A** direct (same population and task), **B** transferable, **C** general learning science, **D** design hypothesis.

- Retrieval practice, spacing, interleaving, worked examples with fading, self-explanation and active learning have support in the general learning-science literature (Level B or C).
- Warnings about AI: a randomized study reported that unrestricted AI access harmed later unaided math performance, while a guarded tutor reduced the harm (Bastani 2025). A randomized study reported gains from a designed AI physics tutor (Kestin 2025). Other 2025 work reports that heavy reliance can reduce metacognitive effort (Fan 2025).
- A 2025 ChatGPT meta-analysis (Wang and Fan) was retracted in April 2026 and is **not** used as support.
- Mastery thresholds, review intervals and success-rate targets are design hypotheses (Level D), not research results.
- There is no verified controlled study of Claude-based tutoring, and no verified study of AI tutors for most of the disciplines covered here.

Details, with verification status for each citation, are in `.claude/skills/learning-coach-core/references/research-evidence.md`.

## Checks you can run

```bash
python3 evals/verify_examples.py   # needs sympy; uses gcc and javac if present
python3 evals/validate_repo.py     # structure, frontmatter, links, dash check
```

The first checks the numbers and code outputs in the examples. The second checks structure. Neither tests teaching quality.

## Limitations

- **Not tested with a live model.** Scenarios and a rubric are provided in `evals/`. Nothing has been run or scored.
- **No outcome evidence.** It is unknown whether students learn more with these skills.
- **Frontmatter rules are unverified.** The Agent Skills specification could not be fetched while building this. The name and description limits were used from prior knowledge. Check them against the current Claude Code documentation.
- **Some citations are only partly verified.** Items are marked in the evidence file. Do not copy a citation from this repository into your own work without checking it.
- **Subject coverage is a default, not your syllabus.** Topic lists follow common university courses. Tell the tutor your course, textbook and exam format.
- **Practical skills.** Conversation does not replace laboratories, workshops or clinical training. Boundaries are written into the engineering, chemistry and biomedical skills. This is education, not medical, structural or electrical safety advice.
- **Academic integrity.** The skills coach rather than complete graded work, and will not solve an exam in progress. Follow your institution's rules.
- **Models make mistakes.** Check key results against your textbook.

## Credit

The three-mode idea (Normal, Widget, Ultra), the page features and timing, the page-building recipe, the photo-marking method and the example pages come from **Teach Me Anything** by Kenzie (GitHub [@MyBoyAKS](https://github.com/MyBoyAKS), repository https://github.com/MyBoyAKS/Teach-Me-Anything), and from a learner's written description of how they like to learn. The documents there are CC BY 4.0. The code (`scripts/annotate_photo.py` and the three pages in `examples/`) is MIT licensed and copied unchanged except for a header comment. The mode files here adapt that work to this repository's rules, add subject fit and verification rules, and are changed from the originals. An older uploaded copy of that project was cut off, so the current repository was read instead. Its evidence table is quoted from its own note and has not been independently verified.

## Contributing and license

No license has been chosen yet. Add one before sharing publicly. Nothing in this repository has been committed or pushed by the tooling that created it.
