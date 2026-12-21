# Calculus: Misconception Library

Labels: **[Lit]** means the pattern is reported in the education literature and I am confident of it, but the exact source was not re-verified in this build; **[H]** means practitioner-reported hypothesis. Treat both as things to test with the diagnostic question, not as facts about this student. Evidence base overview: `learning-coach-core/references/research-evidence.md`.

Each entry: belief, why it arises, correct idea, diagnostic question, corrective exercise, follow-up.

## C1. A derivative of zero means a maximum or minimum [Lit]
- **Why:** examples in class are all parabolas.
- **Correct:** f'(c) = 0 marks a critical point. f(x) = x^3 has f'(0) = 0 and no extremum. Use sign change of f' or the second derivative test.
- **Diagnostic:** "f(x) = x^3. f'(0) = 0. Is there a max or min at 0?"
- **Exercise:** sketch f' and f for x^3, x^4, -x^4 side by side and compare sign patterns of f'.
- **Follow-up:** "Can a function have a maximum where f' does not exist?" (|x| at 0)

## C2. The product rule is (fg)' = f'g' [Lit]
- **Why:** the sum rule is termwise, so students expect the same.
- **Correct:** (fg)' = f'g + fg'. Test with f = g = x.
- **Diagnostic:** "Differentiate x * x two ways."
- **Exercise:** area model: a square of side x grows by two strips (see the core dialogue).
- **Follow-up:** differentiate x^2 sin x and check against a numeric slope.

## C3. Chain rule forgotten: d/dx sin(3x) = cos(3x) [Lit]
- **Why:** the inside function looks like x.
- **Correct:** multiply by the derivative of the inside: 3 cos(3x).
- **Diagnostic:** test near x = 0 where sin(3x) is about 3x.
- **Exercise:** differentiate sin(5x), cos(x^2), e^(sin x), each time naming outside and inside.
- **Follow-up:** differentiate a three-layer composition.

## C4. The limit is a value the function reaches, or never reaches [Lit]
- **Why:** informal language like "approaches" and "gets closer".
- **Correct:** the limit as x tends to a depends on values near a, not at a. A function can equal its limit at a, differ from it, or be undefined there.
- **Diagnostic:** "Let f(x) = (x^2 - 1)/(x - 1). What is the limit at 1? What is f(1)?"
- **Exercise:** tables from both sides for three functions: removable hole, jump, and one that equals its limit.
- **Follow-up:** "Can a limit exist where f is undefined? Can f be defined and the limit not exist?"

## C5. Continuity and differentiability are the same [Lit]
- **Why:** smooth graphs dominate the examples.
- **Correct:** differentiable implies continuous, not the reverse. |x| is continuous at 0 and not differentiable there.
- **Diagnostic:** "Is |x| differentiable at 0? Is it continuous?"
- **Exercise:** compute left and right difference quotients of |x| at 0.
- **Follow-up:** "Why does differentiable imply continuous?"

## C6. L'Hopital applies to any fraction [Lit]
- **Why:** it is a "limit-solving" trick.
- **Correct:** only for 0/0 or infinity/infinity (and after verifying the conditions), and the limit of f'/g' must exist.
- **Diagnostic:** "lim x to 0 of (1 + x)/x. Apply L'Hopital?" (not indeterminate, the limit does not exist)
- **Exercise:** classify five limits by form before computing.
- **Follow-up:** a limit where repeated L'Hopital fails to settle.

## C7. If the terms go to zero, the series converges [Lit]
- **Why:** it is a true condition for convergence, misread as sufficient.
- **Correct:** necessary, not sufficient. The harmonic series diverges.
- **Diagnostic:** "The terms of the sum of 1/n tend to 0. Does the sum converge?"
- **Exercise:** group the terms 1/3 + 1/4, then 1/5 to 1/8, and so on, each group at least 1/2.
- **Follow-up:** compare with the sum of 1/n^2.

## C8. The integral is always an area (and always positive) [Lit]
- **Why:** first introduction uses positive functions.
- **Correct:** the definite integral is signed. Area is the integral of |f|.
- **Diagnostic:** "The integral of sin x from 0 to 2 pi. Area under the curve?" (integral is 0)
- **Exercise:** split at the zeros and compute signed pieces and total area.
- **Follow-up:** interpret the integral of velocity versus the integral of speed.

## C9. The integral of a product is the product of integrals; dropping +C [H]
- **Why:** the linearity of the integral is overgeneralized; constants feel optional.
- **Correct:** the integral is linear over sums and constant factors only. +C records a family of antiderivatives and matters when solving for a particular one.
- **Diagnostic:** "Integral of x cos x: is it (x^2/2)(sin x)?" Differentiate to test.
- **Exercise:** error analysis on three wrong "product" antiderivatives.
- **Follow-up:** choose u and dv for the integral of x cos x.

## C10. Partial derivatives existing means the function is nice [Lit]
- **Why:** in one variable, differentiable means smooth.
- **Correct:** a function of two variables can have both partial derivatives at a point and still be discontinuous there. Example: f(x, y) = xy/(x^2 + y^2) with f(0, 0) = 0.
- **Diagnostic:** "Compute the partials at the origin, then approach (0,0) along y = x."
- **Exercise:** show the partials exist and equal 0, then show the limit along y = x is 1/2.
- **Follow-up:** "What extra condition guarantees differentiability?" (continuous partials)

## C11. Substituting numbers before differentiating (related rates) [H]
- **Why:** it feels simpler to plug in early.
- **Correct:** relate the variables, differentiate with respect to time while the quantities are still variables, and then substitute the instantaneous values.
- **Diagnostic:** "A 5 m ladder slides, base 3 m from the wall. If you set x = 3 first, what happens to dx/dt in your equation?"
- **Exercise:** redo the problem in the right order and compare.
- **Follow-up:** sign of the rate, units, and plausibility.
