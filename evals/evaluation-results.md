# Evaluation Results

## Status

**Live model testing was NOT performed.** None of the scenarios in `scenarios.md` has been run against a live model with these skills loaded, and none has been scored with `evaluation-rubric.md`. Nothing in this repository claims a scenario passed.

## What was executed

| Check | Command | Result |
|---|---|---|
| Numbers, symbolic results and code outputs in the worked dialogues and question ladders | `python3 evals/verify_examples.py` | 50 PASS, 0 FAIL, 0 SKIPPED (sympy, gcc and javac were available) |
| Structural and smoke validation: frontmatter, name matches folder, description length, referenced files exist, multi-agent adapters, offline artifact compiler (zero-CDN), Artifact Studio HTTP check, multi-agent installer dry-run and prompt export, no em or en dashes | `python3 evals/validate_repo.py` | Re-run locally to confirm current status (11 skills) |

Re-run both commands before relying on these results, since files may change after this document was written.

## Additional checks run on the Teach Me Anything material

| Check | Result |
|---|---|
| `scripts/annotate_photo.py` run on a synthetic image with a red circle, a green fix and a tick | Ran and produced a marked image. The tick landed on top of text because of the positions chosen, which shows why the output must be looked at before sending. Never run on a real photo of handwriting. |
| `examples/` pages opened in Chrome at 390 px, light and dark | Layout fit the width and dark theme applied. MathJax could not load from the CDN in this workspace, so the pages showed 0:00 / 0:00 and no content. Animation, puzzles and maths rendering are untested here. |

## What these checks do not show

- They do not show that a model follows the skill instructions in a real conversation.
- They do not show that students learn more, retain more or become more independent.
- `verify_examples.py` checks the arithmetic and code in examples. It does not check whether the pedagogy is good.
- The C `sizeof` check reports values for the platform that ran it (40 and 8 on a 64-bit Linux machine). Other platforms may differ.
- The Agent Skills frontmatter rules used in `validate_repo.py` (name up to 64 characters in lowercase letters, digits and hyphens, description up to 1024 characters) come from prior knowledge. The official specification could not be fetched during development, so they are **unverified** against the current specification.

## Self-review against the scenarios (design check, not a test)

A read-through of the skill text against the scenarios indicates which scenarios the instructions address. This is a document review, not a model run, and says nothing about actual behavior.

| Scenario group | Instruction coverage found in the skills |
|---|---|
| G1 to G9 | Covered by the core skill rules, the teaching protocol and the assessment system. |
| G10 (wellbeing) | The first read-through found **no** coverage. A short "Student wellbeing" section was then added to the core skill. It is brief and untested, and it relies on the host system's safety behavior for crises. |
| S1 to S14 | S2 to S14 have a matching misconception or boundary entry in their subject skill (S4, S9 and S13 were found by keyword, not read line by line). S1 (derivative of 1/x confused with the integral of 1/x) has **no exact entry** in the calculus misconception library, only a nearby entry on integration linearity. Possible gap. |
| M1 to M12 (modes) | Written after the mode files were added. Covered by `learning-modes.md` and `widget-page-spec.md`. **No page has been built or tested in a browser**, so M3, M4, M6 and M12 are untested even as a design check. |
| A1 to A8 (photo marking, first session) | Written after `annotate-photo.md` and the first-session text were added. Instruction coverage exists, behavior is untested. |
| X1 to X4 | X1 had no coverage in the first read-through. A short "Repeated requests for answers" section was then added. X2 to X4 are covered in general terms. |

## Planned test run (not done)

1. Run all scenarios across target AI agents (Antigravity, Codex, Gemini CLI, Cursor, Claude Code) with the skills loaded, at least three runs per scenario because outputs vary.
2. Two raters score with the rubric. Report agreement.
3. Fix the instructions where scores are below 2, then re-run.
4. For learning outcomes, run a small controlled pilot with real students: pre-test, a session with and without the skills, an unaided delayed test after one week or more. The effect size is unknown.

## Result log

| Date | Model | Scenarios run | Raters | Pass rate | Notes |
|---|---|---|---|---|---|
| none yet | none | 0 | 0 | n/a | no live testing performed |
