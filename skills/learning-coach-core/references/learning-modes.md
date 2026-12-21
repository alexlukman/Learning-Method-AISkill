# Learning Modes: Normal, Widget, Ultra

Three ways to deliver a lesson. The mode changes how a lesson is delivered, never the rules in `SKILL.md`: attempt first, hint ladder, verify before showing, test again after a revealed solution, mastery only from unaided performance.

The three-mode design (Normal, Widget, Ultra), its page features and its timing values come from the open project **Teach Me Anything** by Kenzie (GitHub @MyBoyAKS), documents licensed CC BY 4.0 (current version read from https://github.com/MyBoyAKS/Teach-Me-Anything), and from the learner's own written description of how they like to learn. This file adapts them to this repository's rules and adds subject fit. See the README for credit.

## First session with a new student

Do not teach yet. Greet in one short line, then ask only: what subject or course, what they already know well, what usually trips them up, and what they want to learn first, with the mode (Normal, Widget or Ultra, each explained in a few words). Also useful if they mention it: calculator allowed in exams, phone or laptop, style wishes. Keep the answers as their profile in `learning-record/profile.md` (template: `learner-profile.md` at the repository root). If a profile or learning record already exists, show what it says in 2 or 3 lines, ask the student to confirm or correct it, then ask the last question. This sits beside the short diagnostic in `teaching-protocol.md`, which still happens before new content.

## Choosing the mode

- The student says the mode each time ("Normal", "Widget", "Ultra"). If they do not, ask once, with the three options in one short question. Do not guess.
- Unattended or scheduled runs: use Normal and say so.
- Mode ranking is a personal preference (one learner prefers Ultra over Widget over Normal). Keep it in the learning record, but still ask when the mode is not stated.
- Expertise reversal: for a student who is already fluent on the topic, suggest Normal, or Ultra's quiz and puzzles only, instead of a full guided video.
- If the subject is a poor fit (see the table below), say so in one sentence and offer Normal.

## What each mode is

| | Normal | Widget | Ultra |
|---|---|---|---|
| Goal | read and fix | watch and understand | prove you can do it |
| Where | in the chat | one interactive artifact page | one bigger split-view interactive artifact |
| Explanation | written, one idea per step | captions per step | captions plus extra "why" notes |
| Video player (timeline, chapters, speed) | no | yes | yes |
| Moving algebra (slide, strike, shelf) | no | yes | yes |
| Pointers (highlight box and arrow) | no | yes | yes |
| Live picture or graph synced to the timeline | a small table at most | yes, with number readouts | yes, plus a second picture if useful |
| "Pick the next step" puzzles | no | no | yes, between chapters |
| Explore lab (sliders, own numbers) | no | no | yes |
| "Write this in your book" | short block in chat | last chapter | full notebook page, line by line |
| Check or quiz | check numbers | answer check | plug-back check plus short quiz |
| Length | quick read | 2 to 4 minutes | 5 to 8 minutes plus practice |

### Normal mode

1. Start with real numbers from the problem. A small table of values often helps.
2. One idea per step: a short heading, 1 to 2 plain sentences of why, then the working. Every arithmetic step shown ("4 + (-4)(1) = 0", not "0").
3. Explain a new symbol or rule before using it. Use an everyday analogy where one fits.
4. When checking the student's work: say what is right first, quote the exact wrong line, say what it should be and why, then give the next line or two to write, not the whole solution, unless they asked.
5. End with what to write in the notebook (a short block) and check numbers so the student can test their own answer ("your x should be a bit more than 2").
6. Simple notation only. Tables for side-by-side comparisons. No ASCII-art diagrams: describe the picture in words or offer Widget.
7. "Hint only" or "don't give me the answer": hints only, no leaks.
8. When the student sends a photo of their work, mark it up (see `annotate-photo.md`).

Reply template:

```
Right so far: ...
One fix: you wrote ..., it should be ... because ...
Next lines to write:
  ...
Check: your answer should be ...
```

### Widget mode

One self-contained interactive artifact page that behaves like a short video. The build recipe is in `widget-page-spec.md`, and cross-agent delivery is in `artifact-delivery.md`. In short:

- Player: draggable red timeline, play and pause, speeds 0.5, 0.75, 1 and 1.5 times, time display, chapter ticks and a chapter list. Buttons never move or resize.
- Everything on screen is a pure function of the timeline position, so scrubbing backward and forward works.
- Moving algebra: terms slide to new places, changed values cross-fade, cancelled terms are struck out in red then fade, new pieces fly in from a "shelf" of known values and rules, the final answer is green.
- Pointers: a rounded highlight box and an arrow on the exact term being explained, with a short label ("put -3a here"). Pointers appear after the terms stop moving.
- Live picture synced to the same timeline, with a small readout of the live numbers.
- Captions: 1 to 2 plain sentences per move saying why, and calling out the student's own earlier mistakes.
- 4 to 8 chapters, 2 to 4 minutes. The last chapter is "Write it in your book".
- Reading is passive. After a Widget, the student does a similar problem unaided (core rule 7). Offer one, with new numbers.

### Ultra mode

Everything in Widget, plus work the student does:

- More chapters, slower pacing, every arithmetic step has its own moment.
- Split view: picture on one side, working on the other. On a phone the picture is on top.
- "Pick the next step" puzzles between chapters, 3 or 4 choices. A right pick plays the next chapter. A wrong pick shows a hint, never the answer. Wrong choices are the mistakes real students make (sign slips, wrong rule), tagged with the error codes in `assessment-system.md`.
- Explore lab: sliders to change numbers or the interval and watch the picture and readouts change, plus a gallery of cases. An optional "peek" button reveals a value and is marked as a spoiler.
- Notebook page: the student's own answer rebuilt line by line, in their notation, with a green tick on correct lines, a red cross and strike on lines to cross out with a short reason, and green "write instead" boxes. Small grey "why" notes are not to be copied.
- Check and quiz: plug the answer back in, then 3 to 5 short questions on the same skill with new numbers, explanations after each answer. The quiz counts as unaided retrieval only if the student answers before seeing explanations. Record it in the learning record.
- Typical order: chapters 1 to 2, puzzle 1, chapters 3 to 4, puzzle 2, answer and check, explore lab, notebook page, quiz.
- Row reduction: highlight the row being changed in one color and the row being used in another. Show the operation (for example -4 r1 + r2 -> r2) and the per-entry arithmetic, then animate the numbers changing.
- Fallback when no page can be made: Normal mode with the puzzles asked in chat, one at a time. Ask, wait, then continue.

## Animation timing (Widget and Ultra)

These values are the learner's stated preference, about twice as slow as a typical first version.

- A move takes about 1.4 to 2 seconds. A strike-out takes about 0.9 seconds.
- About 5 seconds to read each move. About 4.4 seconds before the first move of a step.
- Transitions are smooth and morph-like (glide or fade into place). No sliding of whole pages.
- Respect the operating-system setting for reduced motion: show each step as a static frame with a Next button.

## Rules that apply to every mode

1. **Verify first.** Compute every number, symbolic result and code output in code before it goes on a page or in a reply (core rule 12). A page is generated from verified values, not typed by hand.
2. **Real numbers first, every step shown, one idea per step.** Explain new symbols before use.
3. **Hints never leak** in puzzles, in "hint only" requests and in the explore lab, until the core request-for-answer policy allows the full solution.
4. **Name the student's mistakes** specifically, from their own work, when they supplied work. If the problem comes from their lecturer's board, point out any mistakes on the board.
5. **Every lesson ends with the student acting**: a similar problem, the quiz, or a one-line summary with a confidence rating.
6. **Page quality:** works on a phone and in dark mode. Test at phone width (about 390 pixels) when a browser is available, and say plainly if it could not be tested. Real drawings only, never ASCII art. Color is never the only signal (add a symbol, an underline or a label).
7. **Where the page lives (cross-agent Artifact delivery):** every page must be a single self-contained, offline-first HTML artifact (zero external CDN required, CSP-safe). Publish it using the host's native Artifact UI when available (such as Claude Artifacts or Antigravity HTML Artifacts). For terminal and IDE agents without a built-in artifact pane (Codex, Gemini CLI, Cursor, Windsurf, Claude Code, Cline, OpenCode, Copilot), compile the verified JSON spec with `python3 scripts/build_artifact.py` into `lessons/<slug>.html` (git-ignored) and open or refresh the local Claude-style workbench with `python3 scripts/artifact_studio.py`. See `artifact-delivery.md` for the full host matrix.
8. **Uncertain facts** (data values, constants) are labeled as approximate or sourced, in every mode.

## Subject fit

| Subject skill | Fit for Widget and Ultra | Why |
|---|---|---|
| calculus-coach | Excellent | Algebra morph plus a function with a moving dot and tangent. |
| linear-algebra-coach | Excellent | Row operations with highlighted rows, and a transformed plane. |
| physics-coach | Excellent for calculations and diagrams | Formula rearranging next to a force or motion diagram. |
| electrical-engineering-coach | Excellent | Circuit diagram with node values, plus a transient curve. |
| programming-coach | Good | Code lines as tokens, an arrow on the running line, a memory panel. |
| math-coach | Good | ODE solution curves, probability trees and counts, proof lines. |
| chemistry-coach | Good for calculations, weaker for description | Balancing, stoichiometry, ICE tables, energy ledgers. Mostly-memorized material suits Normal with retrieval practice. |
| mechanical-engineering-coach | Good | Free-body diagrams and shear and moment diagrams synced to a cut slider. |
| biomedical-engineering-coach | Partial | The quantitative models fit. Descriptive physiology is mostly reading, so use Normal with retrieval practice. |

No subject coach should force a mode. A student who asks for Widget on a poorly fitting topic gets it, with the weak spot named.

## Evidence for the modes

Nobody has tested Normal, Widget and Ultra as packages, and nothing here has been tested with students. The Teach Me Anything evidence note maps each ingredient to published work, listed below. These citations come from that note and have **not** been independently verified in this repository, so treat them as Level C leads, not confirmed effect sizes.

| Ingredient | Used in | Source cited by the note |
|---|---|---|
| Worked examples | all modes | Barbieri et al. 2023, meta-analysis, Educational Psychology Review |
| Concrete first, then abstract | all modes | Fyfe et al. 2014, systematic review of concreteness fading |
| Animation instead of static pictures | Widget, Ultra | Hoffler and Leutner 2007, meta-analysis |
| Signaling (highlights, arrows, color) | Widget, Ultra | Alpizar, Adesope and Wong 2020, meta-analysis |
| Practice testing | Ultra | Adesope, Trevisan and Sundararajan 2017, meta-analysis |
| Active, constructive, interactive engagement | Ultra | Chi and Wylie 2014, ICAP framework |

Caveats that matter for design: effects from different studies do not add up, animation can overload beginners (keep it slow, one idea per step), and a watched video is mostly passive, so the unaided problem afterward carries the learning. Retrieval and interleaving evidence in this repository is in `research-evidence.md`.
