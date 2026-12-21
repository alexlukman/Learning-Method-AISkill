# Widget and Ultra Page Spec

A build recipe for the interactive lesson page. Sections 2 and 4 to 6 and the data model in section 11 are adapted from `TMA_WIDGET_ENGINE.md` in **Teach Me Anything** by Kenzie (GitHub @MyBoyAKS, CC BY 4.0), with additions for this repository (verification first, accessibility, the Ultra parts). Three working example pages from that project are in `../examples/` (MIT license, copied unchanged). This recipe has not been run through a browser test suite here, so test each page it produces.

## 1. Before writing any HTML

1. Settle the problem, the student's own working (if any) and the learning objective.
2. Compute everything in code first: every intermediate value, every symbolic step, every quiz answer. Save the verified values as a data structure (JSON or a Python dict) and generate the page from it. Never type numbers into the page by hand.
3. Write the chapter list: 4 to 8 chapters for Widget, up to 8 plus puzzles and a quiz for Ultra. Each chapter has one idea, a chip title, one main sentence, the maths before and after, a note, and a picture state.
4. Decide the picture: a function graph, a diagram, a code memory panel, a circuit, a beam. Draw it as SVG or canvas. Never ASCII art.

## 2. Architecture (offline-first and CSP-safe)

- One self-contained HTML file with inline CSS and JavaScript, and **zero required external CDN calls**. External script tags (like MathJax or Google Fonts) are blocked in strict CSP artifact iframes and fail offline, leaving blank `0:00 / 0:00` screens.
- Use the built-in lightweight TeX-to-HTML/SVG math renderer bundled by `scripts/build_artifact.py` (supports fractions, roots, superscripts, subscripts, Greek letters, calculus operators, vectors, and symbols completely offline). Never block rendering on an external CDN callback.
- Preferred build path (works reliably across all models and agents): compute and verify all math/code values in Python, write a structured JSON lesson spec, and compile it with `python3 scripts/build_artifact.py lesson.json -o lessons/lesson.html`.
- Manual HTML fallback (for agents without a shell): follow sections 3 to 11 below to emit a single self-contained offline HTML artifact directly.
- State is one number: the timeline position `t` in seconds. Everything on screen is `render(t)`, a pure function of `t` and the chapter data. Play advances `t`. The slider sets `t`. Scrubbing back and forth is therefore smooth and cannot desync.
- Chapters are an array of `{id, start, end, chip, sentence, note, mathBefore, mathAfter, pointers, picture}`. Chapter ticks and the chapter list are generated from it.
- Ultra adds `puzzles` (between chapters), `lab`, `notebook` and `quiz` sections, each independent of `t`, plus a theme toggle (Auto/Light/Dark) and a "Copy progress summary" action so the student can paste unaided quiz results back to any AI agent.

## 3. Screen layout (top to bottom)

1. Chapter chip (small label, for example "Step 2: f'(x) = 0").
2. Main sentence: what is happening and why.
3. The moving maths.
4. Note box: the small detail, the check, the trap, and the student's own past mistake if relevant.
5. The picture, with a live number readout inside it.
6. The player bar: red timeline slider, play and pause, speed button (0.5, 0.75, 1, 1.5), time display, chapter list. Buttons keep fixed size and position.

Ultra split view: on wide screens picture on one side and working on the other. On a phone, stacked with the picture on top.

## 4. Equation morph

Give every term a stable token id. Between two steps:

| Situation | Animation |
|---|---|
| Token in both steps | slides to its new position |
| Token whose value changes (7 becomes 4) | cross-fade |
| Token that disappears or cancels | struck out in red, about 0.9 s, then fades |
| New token | fades or grows in, flying in from the "shelf" of known rules or values when it comes from a rule (for example cos(pi/6) = sqrt(3)/2) |
| Final answer | highlighted green |

Colors carry meaning (added or subtracted, cancelled, moved, sign trap), and each color is paired with a second signal (a symbol, underline or label) for accessibility and for dark mode.

Timing: moves 1.4 to 2 s, strike-outs about 0.9 s, about 5 s reading per move, about 4.4 s before the first move of a step. No sliding of whole pages.

## 5. Pointers

For any step about a specific term: a rounded highlight box, an arrow, and a short label. For a substitution, a curved arrow from the source term to the place it replaces. Pointers fade in after the terms finish moving. Orange is the thing being done now, blue is the other piece, green is the answer or check.

## 6. Picture sync

The picture animates over the same chapter times: a dot sliding on a curve with its tangent (green going up, red going down), lines moving, a shape stretching, a memory box changing, current flowing. The picture may switch mid-video when another view explains better (for example y = sin x with the line y = 1/2). A small readout shows live numbers (x, slope, height, voltage, force).

## 7. Ultra parts

- **Puzzle:** pause the video, ask one question with 3 or 4 choices. Right: play the next chapter. Wrong: show a hint that points to the relevant earlier line, never the answer. Wrong choices are real student mistakes. Keep an error code per wrong choice (see `assessment-system.md`). Count attempts.
- **Explore lab:** sliders for parameters or the interval, live picture and readouts, a gallery of cases with tick and cross chips, an optional "peek" button clearly marked as a spoiler.
- **Notebook page:** lined paper. The student's own lines rebuilt in their notation, a green tick on correct lines, a red cross and strike on lines to cross out with a short reason, green dashed "write next" and "write instead" boxes, small grey why-notes that are not to be copied.
- **Check and quiz:** plug the answer back in, then 3 to 5 questions on the same skill with new numbers, answered before the explanation is shown. Show a score and name the error types.

## 8. Page rules

- Works on a phone: test at about 390 pixels wide. Tap targets about 44 pixels. No horizontal scrolling. Keep each maths line short enough to fit, breaking long expressions onto several lines.
- Works in dark mode: define colors as CSS variables with a `prefers-color-scheme: dark` set. Test both.
- Respect `prefers-reduced-motion`: show static frames with Next and Back buttons.
- Real typeset maths for any formula. A calculator is not assumed: show hand methods when the student has no calculator in exams.
- No personal data on the page beyond what the student supplied for this lesson. No analytics, no external calls, and no external CDN dependencies required for rendering.

## 9. Per-subject picture and token ideas

| Subject | Tokens | Picture |
|---|---|---|
| Calculus | terms of the expression | curve, moving dot, tangent, shaded area |
| Linear algebra | matrix entries, equation rows | transformed unit square and grid, vectors, subspaces |
| Programming | code lines and variable values | memory boxes and arrows, call stack, output |
| Physics | formula terms, units | force diagram, motion strip, field lines |
| Math | ODE terms, proof lines, probabilities | solution curves, trees, dot arrays |
| Chemistry | coefficients, species | molecule sketches, concentration versus time, energy ledger |
| Mechanical | forces and moments | free-body diagram, shear and moment diagrams |
| Electrical | circuit equations | circuit diagram with node values, transient curve |
| Biomedical | model terms and units | vessel, cell membrane, signal chain |

## 10. QA checklist before sending

1. Every number on the page matches the verified data. Re-run the verification script after any edit.
2. Scrub the timeline back and forth: nothing breaks or sticks.
3. Phone width and dark mode checked, or the message to the student says they were not checked.
4. Puzzle hints do not contain the answer.
5. The last chapter has the exact lines to copy into the notebook.
6. The student ends with something to do unaided.

## 11. Data model and layout (adapted from the Teach Me Anything engine note)

**Chapters, frames, tokens.** A lesson is chapters. A chapter is frames. A frame is a row of named tokens plus a main sentence, a note, a hold time in seconds, a picture state and pointers. The token id is the key idea: the same id in two frames is the same object, so it slides. The same id with different text cross-fades. An id that vanishes is struck out. A new id fades in.

```js
const t  = (id, tex, cls) => ({id, tex, c: cls || ''});   // one token
const fr = (id, top, bot) => ({frac: true, id, top, bot}); // a fraction of tokens
const BR = {br: true};                                    // line break
// frame: {row:[...tokens], say:'main sentence', note:'note box', hold:7, g:{...picture state}, pt:[...pointers]}
```

**Timeline.** Each frame has a transition time `TR` (about 2 s), a hold time and a start time. `render(T)` finds the frame whose start is at or before `T`, and `p = (T - start) / TR` goes from 0 to 1 during the transition.

**Layout by measuring (the FLIP idea).** For every frame, lay out the tokens normally in a hidden layer (flexbox, fractions as a column with a bar). Measure each token's box. Draw visible copies absolutely positioned and, during a transition, interpolate between the two measured boxes with an ease-in-out. Re-measure on resize.

**Strike-outs.** A red bar inside the token scales from 0 to full width during the first 45% of the transition, then the token fades.

**Text.** The main sentence and the note are layered divs that cross-fade: old text fades out in the first half of the transition, new text fades in during the second half. Typeset the maths in them once at build time.

**Pointers.** Draw them in an SVG overlay using the final measured boxes of the current frame. `{ids, label, side}` draws a rounded box around the union of those tokens and a curved arrow from a label above or below. `{from, to, label}` draws a filled box on the source, a dashed box on the target and a curved arrow routed around the side. Old pointers fade out in the first 30% of the transition, new ones fade in during the last 30%.

**Picture.** A function `drawG(g, u)` redraws an SVG from the frame's picture state, where `u` goes from 0 to 1 across the frame. Put a small readout inside the picture where it does not cover the key point.

**Player.** A range input from 0 to the total time calls `render(value)`. A play loop with `requestAnimationFrame` multiplies the time step by the speed. Chapter ticks sit at `chapter.start / total`. Chapter buttons jump to `start + TR`.

**Examples.** Read `../examples/calculus-ultra-artifact.json` and `../examples/calculus-ultra-artifact.html` for a complete offline-first Ultra artifact built by `scripts/build_artifact.py`, and `../examples/widget-demo-basic.html`, `widget-demo-pointers.html` and `ultra-puzzle-demo.html` for the original Teach Me Anything MIT reference demos (see `../examples/NOTICE.md`).
