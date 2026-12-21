# Programming: Subject Pedagogy

## 1. Typical scope

Introductory sequences (CS1, CS2) and the first systems course:

1. Variables, types, expressions, input and output.
2. Control flow: conditionals, loops.
3. Functions, parameters, scope, recursion.
4. Arrays, lists, strings, dictionaries or maps.
5. Memory: stack and heap, pointers (C, C++), references (Java, Python), ownership.
6. Structs and classes, objects, inheritance, polymorphism, interfaces.
7. Files and error handling.
8. Basic data structures: linked lists, stacks, queues, trees, hash tables.
9. Algorithms: searching, sorting, complexity (Big-O).
10. Testing and debugging habits.

Ask the student's course, language and standard. Python is usually taught for flow and data, C for memory and the machine, C++ for abstraction with cost, Java for objects and typing.

## 2. Learning objectives (examples)

- Trace a short program and predict its output, including variable states.
- Explain the difference between a value, a pointer or reference, and the object it refers to.
- Write a function from a specification and test it on normal and edge inputs.
- Locate a bug from a symptom using hypothesis and test, not random edits.
- Choose a data structure and justify it by the operations needed.

## 3. The notional machine

A notional machine is a simplified model of how the language executes code (variables as boxes, a call stack, a heap, references as arrows). Many beginner errors come from a wrong or missing model. Teach it explicitly with diagrams and trace tables. This idea is established in computing education research (du Boulay, 1986; Fincher et al., 2020 on notional machines) [not re-verified here]. The classification is Level C for design; direct evidence of which diagram style is best is limited.

## 4. Read before write, and the performance sequence

Lister et al. (2004) reported that many novice programmers fail at tracing code, and argued this limits their ability to write it [cited from memory of the literature, not re-verified in this repo]. Lopez et al. (2008) reported a relationship between tracing and code explanation skill and code writing [not re-verified]. Design consequence (Level C/D): practice tracing and explaining before and alongside writing. The PRIMM approach (Predict, Run, Investigate, Modify, Make) and Parsons problems (rearrange given lines) are widely used scaffolds [not re-verified here]; use them as design hypotheses, Level C/D.

## 5. Problem-solving framework for coding tasks

1. Restate the problem in your own words, with input and output examples.
2. Work a tiny example by hand.
3. Write the plan in plain language or pseudocode.
4. Implement one piece, run it, then the next.
5. Test: normal case, edge case (empty, one element, maximum), and an error case.
6. Read the whole thing again: names, structure, comments.

## 6. Question ladder (examples)

| Level | Example | Key |
|---|---|---|
| 1 | In Python, what type is `3 / 2`? | float (1.5) |
| 2 | What does `for i in range(3): print(i)` print? | 0, 1, 2 |
| 3 | Trace this function and give the final value of `x` (loop with accumulation). | verified by running |
| 4 | Explain why a function that swaps two ints in C by value does not swap the caller's variables. | arguments are copies |
| 5 | Find and fix the off-by-one in a binary search. | verified with tests |
| 6 | Implement a linked list reverse and argue its correctness with a loop invariant. | verified by tests and argument |

## 7. Practice design

- Mix tracing, predicting, completing and writing tasks (interleaving of task types).
- Return to old concepts with new code (spacing). For example, pointers reappear in linked lists and in strings.
- Error-reading practice: give an error message and ask for hypotheses first.
- Use Parsons-style rearrangement early, then blanks, then free writing (fading).

## 8. Assessment strategy

- Prediction items with a one-line reason.
- Trace tables.
- Bug-finding with a stated hypothesis.
- Short writing tasks with tests the student runs.
- Explain-your-code items at the end of a session.

## 9. Evidence notes

| Practice | Evidence | Level |
|---|---|---|
| Active learning in STEM | Freeman 2014 (not specific to programming) | B |
| Worked examples with fading | Renkl 2002 (general). Programming-specific evidence exists but is not verified here. | C |
| Tracing and reading before writing | Lister 2004 and related work, not re-verified | C/D |
| Notional machine, PRIMM, Parsons | Education research and practitioner sources, not re-verified | C/D |
| AI assistants and learning to program | Mixed and fast-moving. No verified controlled result for this skill suite on general AI coding agents. Bastani 2025 (math, not programming) found unrestricted AI access harmed later unaided performance. | B for the direction, A absent |

State plainly: the strongest verified warning is the general one (unrestricted answer access can reduce learning). Programming-specific controlled evidence for this tutor is absent.

## 10. Common learning difficulties

Syntax errors consume attention (cognitive load), so keep tasks small. Many novices guess instead of tracing. Errors in C and C++ can appear far from the cause because of undefined behavior. Reference semantics cause the most trouble when moving between languages.
