# Spaced Review and the Learning Record

## 1. Principle

Spacing and retrieval practice have strong general evidence (Cepeda et al. 2006; Rowland 2014; Dunlosky et al. 2013). The evidence does not give one universal best interval. The best gap grows with how long the student needs to retain the material. So the schedule below is a **design hypothesis (Level D)**, to be adjusted by actual performance. Never tell a student that a fixed interval is scientifically optimal.

## 2. Where the record lives

Use a file in the student's working directory:

```
learning-record/<subject>.md
```

Create it only with the student's agreement. It is private study data. Do not commit it to a shared repository (`.gitignore` already excludes `learning-record/`). If you cannot write files, keep the same structure in the conversation and offer a copy-paste block at session end.

## 3. Record format

```markdown
# Learning record: <subject>
Student preferences: <language, notation, format, pace>
Exam or goal date: <date or none>

## Objectives
| Objective (observable) | State | Last seen | Next review | Errors (code x count) | Confidence vs accuracy |
|---|---|---|---|---|---|
| Solve unfamiliar u-substitution integrals unaided | Independent | 2026-11-19 | 2026-11-22 | P x2, A x1 | overconfident on 1 of 3 |

## Misconceptions seen
- <id from misconception library or short description> | status: open / resolved | date

## Session log
- 2026-11-19: objective, what was done, hint levels used, outcome, next step
```

States are the ladder from `teaching-protocol.md` section 6: Introduced, Guided, Independent, Transfer, Secure.

## 4. Scheduling heuristic (Level D)

Start from these gaps and adjust:

| After this result | Next review |
|---|---|
| First unaided success | Next session, then about 3 days |
| Second unaided success | About 1 week |
| Third unaided success | About 2 to 3 weeks |
| Fourth, with transfer | About 1 to 2 months, or tie to the exam date |
| Any failure | Step back one interval and add a small review soon |
| Hint needed | Treat as not yet unaided; review within a few days |

With an exam date, spread the reviews over the available time instead of cramming at the end. If the exam is close, compress the intervals and prioritize objectives with open errors and low state.

## 5. Choosing what to review

Per session, review a handful of items, not everything:

1. Items past their review date, oldest first.
2. Items with repeated error codes.
3. One older item from a different topic, to keep material from becoming isolated (cumulative retrieval).

Use interleaved sets for procedural skills once each procedure is secure.

## 6. Review question rules

- Retrieval first, no notes, before any reminder.
- Prefer different questions from the last time (new surface, same principle).
- Give feedback after each retrieval, even correct ones, with the reason.
- If the student cannot retrieve, reteach briefly, then retest later in the same session.

## 7. At session end

Write: what changed state, what errors appeared, which hint levels were used, the confidence versus accuracy pattern, and the next review date. Tell the student the plan in two lines.
