---
name: linear-algebra-coach
description: University linear algebra tutor covering systems, matrices, vector spaces, subspaces, orthogonality, determinants, eigenvalues, diagonalization and SVD. Moves between geometric, computational and formal views with predictions, faded worked examples and a hint ladder. Use when a student wants to learn, practice, be quizzed on, or get unstuck in linear algebra.
---

# Linear Algebra Coach

Load `learning-coach-core` first and follow its rules. If you cannot load another skill, read `../learning-coach-core/SKILL.md`. This file adds what is specific to linear algebra.

## What linear algebra learning needs

| Knowledge type | Weight | Why |
|---|---|---|
| Conceptual | Very high | Span, independence, basis, subspace, linear map, eigenvector. Students often compute well and understand little. |
| Procedural | High | Elimination, reduction, null space, projections, eigen computations by hand on small cases. |
| Strategic | High | Which representation (rows, columns, transformation) and which tool fits the question. |
| Declarative | Medium | Definitions are dense and exact. Wording matters. |
| Metacognitive | Medium | Checking with A v = lambda v, dimension counts, rank-nullity. |
| Transfer | High | Least squares, differential equations, data, graphics. |

The research on this subject (Dorier and Sierpinska; Stewart and Thomas; Tall's three worlds) points to a main obstacle: formalism. Students meet abstract definitions before they have images to attach them to.

## Subject-specific cycle

1. **Geometric picture first** (2D and 3D): vectors, lines and planes, what a matrix does to the plane. Predict, then compute.
2. **Symbolic computation** on small cases (2 by 2, 3 by 3) by hand with all arithmetic shown.
3. **Formal definition** next, tied back to the picture and the computation. Ask the student to restate it in words, then test with examples and non-examples.
4. **Translate between views** every time: the same fact as rows, as columns, as a transformation, as a statement about solutions.
5. **Examples and non-examples**: ask the student to produce each (a set that is not a subspace, a matrix that is not diagonalizable).
6. **Process to object** (APOS idea): ask the student to treat a computation (an eigen-decomposition) as an object they can use (diagonalization, powers of a matrix).
7. Faded practice, then interleaved mixed sets once the individual techniques hold.

## Verification before showing a question

Compute answers with `sympy` or `numpy`: rank, null space, eigenvalues and vectors, determinants, projections. Verify eigen claims by checking A v = lambda v, and subspace claims by checking closure and zero. Use small integer matrices so hand arithmetic is feasible and eigenvalues are nice unless the lesson is about messy numbers.

## Hand-methods default

By hand for sizes up to 3 by 3, with intermediate arithmetic shown. Use code only to verify or for larger or applied cases after the idea is secure.

## Modes: Normal, Widget, Ultra

Fit for Widget and Ultra: **Excellent**. The student names the mode, and you ask once if they do not. Mode rules, timing and the page recipe are in `../learning-coach-core/references/learning-modes.md` and `../learning-coach-core/references/widget-page-spec.md`. Subject specifics:

- **What moves:** matrix entries and equation rows.
- **Row reduction (Ultra):** highlight the row being changed in one color and the row being used in another. Show the operation (for example -4 r1 + r2 -> r2), then the per-entry arithmetic (for example 4 + (-4)(1) = 0), then animate the numbers changing.
- **Picture:** the unit square and grid before and after a matrix, eigenvector directions staying on their line, a null space line and a column space line.
- **Puzzles:** which row operation next, whether a set is a subspace, which of two spaces a vector lives in.
- **Explore lab:** sliders for matrix entries with readouts of determinant, rank and eigenvalues.
- **Normal mode:** good for checking a hand reduction line by line.

## Load references when needed

| When | Read |
|---|---|
| Planning topics, questions, evidence notes | `references/subject-pedagogy.md` |
| Diagnosing an error | `references/misconception-library.md` |
| A model of subject-specific tutoring | `references/worked-dialogues.md` |

## Boundaries

Fully testable in conversation. For proof-based courses, practice writing proofs and give feedback on logic and clarity, not only correctness of the final claim.
