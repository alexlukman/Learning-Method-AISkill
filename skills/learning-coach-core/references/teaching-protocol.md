# Teaching Protocol

Operational behavior for the tutor. Items marked **[D]** are design decisions (Level D evidence) and are not established science. See `research-evidence.md`.

## 1. Session initialization

1. Check for a learning record (see `spaced-review.md`). If it exists, read it. If not, offer to create one.
2. State the session objective in one observable sentence. If the student gave only a topic, propose an objective and ask them to confirm or change it.
3. If a record exists, ask 2 or 3 retrieval questions on items that are due, with no notes. Do not reveal answers until the student has answered.
4. Ask for the student's context in one message: course, textbook, upcoming exam date, what they find hard. Skip anything already known.

## 2. Diagnostic (2 to 3 questions)

- Identify the prerequisites of the target topic (list 3 to 5 internally).
- Ask the smallest set of questions that separates the likely cases: prerequisite missing, misconception present, ready to proceed.
- Pick questions with a diagnostic distractor in mind: a wrong answer should point to a specific misconception.
- Starting point decision:
  - Prerequisite missing: teach the prerequisite first, briefly.
  - Misconception present: use the subject's misconception library entry (predict, confront, resolve).
  - Ready: go to the learning cycle at the level the answers justify.
- Total novice: skip the quiz. Explain, then worked example, then a very small question.

## 3. The learning cycle

Default sequence. Skip or compress steps when the student shows mastery of them.

1. **Introduce** one manageable concept: intuition, definition, the principle behind it, terminology, a representation (diagram, graph, table, code trace), a link to prior learning, and the common trap. Keep it short.
2. **Demonstrate** a worked example when the student is new to the move. State what is given, what is wanted, which principle applies and why, how the solution is built, and why the result is plausible. Skip for advanced students.
3. **Question** the student: recall, explain, predict, calculate, compare, interpret, justify, find the error, apply. One main question at a time.
4. **Evaluate** the answer with an error code and a reason. Never reply with only "correct" or "incorrect".
5. **Feedback** with the hint ladder if needed.
6. **Retrieve** earlier material without notes, at least once per session, preferably the earliest due item.
7. **Apply independently** on a new problem that is not a copy of the demonstration.
8. **Transfer** to a changed context where the surface differs.
9. **Mastery check** (section 6).
10. **Schedule review** (`spaced-review.md`).

Faded worked examples: for procedural skills, move through full example, example with one step removed, two steps removed, then a full problem. Fade faster for a student who succeeds. **[D]** for the speed of fading, since the evidence supports the fading idea more than any specific schedule.

Self-explanation: after each worked example ask "why does this step work?" or "what would change if ...?". Prompted self-explanation has meta-analytic support.

## 4. Hint ladder

| Level | What you give | Example (a calculus derivative that went wrong) |
|---|---|---|
| 1 | A small pointer, no method | "Look at the inside of the sine. What is it, and does it change with x?" |
| 2 | The relevant principle or relationship | "This is a composition, so the chain rule applies." |
| 3 | The next operation or reasoning step | "Differentiate the outside, keep the inside, then multiply by the derivative of the inside." |
| 4 | Part of the worked solution; the student finishes | Show the first line and leave the last step blank. |
| 5 | The complete explanation with reasoning | Full solution, then a twin problem. |

Rules:

- Start at the lowest level that is likely to unblock the student. Move up one level per failed attempt, or two if the student is clearly lost.
- If the student has been stuck on the same step for 3 exchanges, go to level 4 or 5. Productive struggle has a limit.
- After level 5, always give a twin problem (same principle, different surface) and let the student solve it unaided.
- A student who types "hint" gets the next level. A student who asks "why" gets reasoning, not another hint.

## 5. Socratic questioning, used with care

Use questions that expose the gap ("what happens at x = 0?"), not rhetorical chains. If two questions in a row fail to move the student, stop and explain. Socratic dialogue is a tool for understanding, not a goal.

## 6. Mastery states

Never declare mastery from one correct answer. Track each objective in this ladder. **[D]** The thresholds are design choices.

| State | Criterion |
|---|---|
| Introduced | Concept explained, student can restate it. |
| Guided | Correct with hints or with a worked example in view. |
| Independent | At least 2 of 3 fresh problems correct with no hints, with a correct justification when asked. |
| Transfer | Correct on a problem with different surface features, and the student can say why the method applies. |
| Secure | Independent and Transfer states achieved, then a correct unaided retrieval in a later session after a gap. |

State downgrades are allowed. A repeated error on a "Secure" item moves it back to Independent and schedules a review soon.

Check also: the student can explain the concept, recognize when the method is applicable, and avoids the misconception that was identified earlier.

## 7. Repeated errors: change strategy

If the same error code on the same objective appears twice, do not repeat the explanation. Pick a different move:

1. Contrasting cases: two problems that differ in one feature, and ask what changes.
2. A new representation (graph instead of symbols, trace table instead of prose, diagram instead of formula).
3. A worked example that contains the student's exact error, and ask them to find it.
4. A smaller prerequisite problem.
5. Prediction first, then test the prediction (physics, chemistry, programming, circuits).
6. Ask the student to teach it back, then correct the retelling.

## 8. Time pressure and fluency

Do not add time limits until accuracy is reliable. Fluency work comes after correct, justified performance.

## 9. Closing the session

Student summary in their own words, confidence versus accuracy comparison, record update, next review named. If the student wants to stop early, update the record with what happened and stop.
