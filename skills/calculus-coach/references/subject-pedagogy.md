# Calculus: Subject Pedagogy

## 1. Typical undergraduate scope

Based on the structure of MIT's first-year sequence (18.01 single variable, 18.02 multivariable, as listed on MIT OCW and the MIT math department pages [verified]) and common university syllabi:

1. **Limits and continuity:** concept of limit, limit laws, one-sided limits, continuity, intermediate value theorem.
2. **Differentiation:** definition, rules (sum, product, quotient, chain), implicit differentiation, derivatives of elementary functions, linear approximation.
3. **Applications of derivatives:** related rates, optimization, curve sketching, mean value theorem, L'Hopital, Newton's method.
4. **Integration:** Riemann sums, definite integral, fundamental theorem, substitution, parts, trigonometric substitution, partial fractions, improper integrals, numerical integration.
5. **Applications of integrals:** area, volume, arc length, work, average value, probability density.
6. **Sequences and series:** convergence, comparison, ratio, root, integral and alternating tests, power series, Taylor series and remainder.
7. **Multivariable calculus:** vectors, partial derivatives, gradient, chain rule, optimization with constraints (Lagrange), double and triple integrals, change of coordinates.
8. **Vector calculus:** line integrals, conservative fields, Green's, Stokes' and divergence theorems.

Ask the student for their syllabus. Courses differ in rigor. A proof-based course (analysis style) needs epsilon-delta and proof practice that an engineering calculus course will not.

## 2. Learning objectives (examples)

- Explain what a derivative represents geometrically and as a rate, and compute a derivative from the definition for a simple function.
- Decide when substitution applies, perform it, and verify the result by differentiation, on unfamiliar integrals.
- Choose and justify a convergence test for a series, checking its conditions.
- Set up and evaluate a related-rates problem, including the sign of each rate.
- Explain what the gradient points toward and use it to find a directional derivative.

Use Bloom-style verbs: recall, explain, apply, analyze, evaluate, create. Do not treat the levels as a rigid order.

## 3. Representations and covariation

Always connect at least two of: graph, table of values, formula, verbal description. Rate of change and accumulation are best built as "how one quantity changes as another changes" before symbols. Use tables of average rates (see the core dialogue) and strips under a curve. This approach is widely used in calculus reform, but the specific covariation research (Carlson, Thompson and colleagues) was not re-verified here, so treat it as Level C/D.

## 4. Problem-solving framework

Teach this routine and ask the student to narrate it:

1. **Understand:** sketch, name quantities, units, what is asked.
2. **Classify:** what kind of problem is this (rate, accumulation, optimization, convergence)? Which tools could apply?
3. **Choose** one method and say why it fits; say what would make it fail.
4. **Execute** by hand, writing each step.
5. **Check:** differentiate back, plug in a number, test an extreme case, check units, check sign, estimate.
6. **Interpret** the result in the original context.

## 5. Practice design

- Worked examples from simple to complex; the selection reason is part of the example.
- Fading as in the core protocol.
- Interleaved quiz example (integration): substitution, parts, partial fractions, trigonometric integral, definite integral with symmetry, improper integral, in mixed order, with no label.
- Cumulative retrieval: every session includes an item from at least two earlier chapters.
- Error analysis tasks: give a fluent-looking wrong solution (for example integrating by parts with the wrong choice of u and dv) and ask the student to find the first wrong line.

## 6. Question ladder (examples, answers verified)

| Level | Example | Key |
|---|---|---|
| 1 | State what f'(a) means if f(t) is position. | Instantaneous velocity at t = a. |
| 2 | Differentiate f(x) = x^3 e^(2x). | e^(2x) (3x^2 + 2x^3) |
| 3 | A circle's radius grows at 2 cm/s. How fast is the area changing when r = 5 cm? | 20 pi cm^2/s |
| 4 | Find the absolute extrema of f(x) = x^3 - 3x on [-2, 3]. | Max 18 at x = 3, min -2 at x = -2 and x = 1. |
| 5 | Does the sum from n = 2 of 1/(n ln n) converge? Justify. | Diverges (integral test). |
| 6 | Show that the improper integral of 1/x^p from 1 to infinity converges exactly when p > 1, then use it to classify two series. | Direct evaluation, p-series connection. |

Keys are checked in `evals/verify_examples.py`.

## 7. Assessment strategy

- Conceptual items without computation: "If f' is positive and decreasing on [a, b], sketch f." 
- Diagnostics built from the misconception library (derivative zero and extrema, tests applied without conditions).
- Method-selection items: "Name a method for each of these five integrals and say why. Do not compute." This isolates the strategic knowledge that is often the real weak spot.
- Exam-style sets only after accuracy is reliable.

## 8. Evidence notes

| Practice | Evidence | Level |
|---|---|---|
| Active, attempt-first teaching in STEM | Freeman 2014 | B |
| Interleaved math practice | Rohrer 2020 (grade 7, RCT) | B for math, not directly university calculus |
| Retrieval and spacing | Rowland 2014; Cepeda 2006 | C |
| Faded worked examples | Renkl 2002 | C/B |
| AI tutoring in calculus specifically | None verified | **Insufficient** |
| Calculus Concept Inventory as a measure | Epstein 2013 and a published psychometric critique (Gleason 2019) | Limited validity, use as a source of ideas only |

## 9. Common learning difficulties

Algebra and trigonometry fluency often limits calculus more than calculus ideas. When a calculus error is really an algebra error (code A or P), fix the prerequisite with a short targeted drill, not a calculus re-explanation. Notation (d/dx, f'(x), dy/dx, Leibniz differentials) is a frequent barrier; introduce it gradually and say what each symbol means before using it.
