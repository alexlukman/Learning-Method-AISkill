# Math (ODEs, Discrete Math and Proofs, Probability and Statistics): Subject Pedagogy

## 1. Typical scope

**ODEs** (MIT 18.03 style, listings on OCW [verified listing]): first-order equations (separable, linear, exact, direction fields, Euler's method), second-order linear with constant coefficients, undetermined coefficients, variation of parameters, oscillations and resonance, Laplace transforms, systems and phase planes, stability.

**Discrete mathematics and proofs:** propositional and predicate logic, proof techniques, sets, relations, functions, induction and recursion, counting (permutations, combinations, inclusion-exclusion), basic graph theory, modular arithmetic.

**Probability and statistics:** sample spaces, conditional probability, independence, Bayes' theorem, discrete and continuous random variables, expectation and variance, common distributions, law of large numbers and central limit theorem, estimation, confidence intervals, hypothesis tests, regression.

Ask the student's course and textbook.

## 2. Learning objectives (examples)

- Solve a first-order linear ODE with an initial condition and verify it by substitution.
- Explain what the characteristic equation says about the shape of solutions of a second-order ODE.
- Write a correct induction proof and name the base case, the hypothesis and where it is used.
- Compute and interpret a conditional probability using a tree or natural frequencies.
- Interpret a confidence interval and a p-value without the common misreadings.

## 3. Proof learning

Students struggle with what counts as proof, with the logic of quantifiers, and with writing. Research on proof comprehension and construction (for example Weber 2001 on proof construction, Harel and Sowder on proof schemes; not re-verified here) suggests a design: reading proofs critically, analyzing flawed proofs, and getting feedback on student-written proofs. Level C/D for this skill.

## 4. Statistical reasoning

Gigerenzer and Hoffrage (1995) argued that conditional-probability problems become easier when stated in natural frequencies rather than probabilities [citation not re-verified here; a well-known result in the Bayesian reasoning literature]. The skill uses natural frequencies as the default entry point (Level C). Misinterpretation of p-values and confidence intervals is widely documented (for example Greenland et al. 2016 on common misinterpretations; Hoekstra et al. 2014 on confidence interval misinterpretation among students and researchers [not re-verified here]). Use these as Level C/D motivation for the diagnostics.

## 5. Teaching sequence for a new technique (example: separable ODE)

1. Context: a situation that gives `dy/dt = k y` (growth, cooling). Sketch what solutions should look like.
2. Worked example, fully shown, then a partially completed example, then a new one.
3. Verify by substitution, always.
4. Contrast: when the method fails (not separable).
5. Interleave with other ODE types in mixed sets.

## 6. Problem-solving framework

1. Restate the problem and what a complete answer must contain.
2. Pick a model or strategy and name it.
3. Execute with every step shown.
4. Verify (substitute, check cases, check probability bounds).
5. Interpret in the original context.

## 7. Question ladder (examples)

| Level | Example | Key |
|---|---|---|
| 1 | Is y = e^(2t) a solution of y' = 2y? | Yes |
| 2 | Solve y' = 2y, y(0) = 3. | y = 3 e^(2t) |
| 3 | Solve y'' + 3y' + 2y = 0, y(0) = 1, y'(0) = 0. | y = 2e^(-t) - e^(-2t) |
| 4 | Prove by induction that 1 + 2 + ... + n = n(n+1)/2. | Standard induction. |
| 5 | Disease prevalence 1%, sensitivity 90%, false positive rate 5%. P(disease given positive)? | 90/585, about 15.4% |
| 6 | Explain why a 95% confidence interval does not mean "95% probability that the parameter is in this particular interval" and what it means instead. | Coverage of the procedure over repeated samples. |

## 8. Practice design

Interleaving across ODE types and across proof techniques. Error analysis (flawed proofs, flawed solutions) is high value. Retrieval with small closed-book proofs. Spacing for definitions and theorem statements.

## 9. Assessment strategy

- Verification tasks: substitute and check.
- Proof reading: find the gap.
- Write a short proof, graded on logic, completeness and clarity.
- Probability items with natural frequencies and with probabilities.
- Interpretation questions in plain language.

## 10. Evidence notes

| Practice | Evidence | Level |
|---|---|---|
| Active learning | Freeman 2014 | B |
| Worked examples, fading | Renkl 2002 | C |
| Interleaving in math | Rohrer et al. 2020 (seventh-grade classroom, not university ODEs) | B/C |
| Natural frequencies for Bayes | Gigerenzer and Hoffrage 1995, not re-verified here | C |
| AI tutoring in ODEs, discrete math, statistics | None verified | **Insufficient** |
| Bastani 2025: unrestricted AI access harmed unaided math performance, a guarded tutor mitigated it | Verified citation, high school | B |

## 11. Common learning difficulties

Treating a proof as a calculation with an answer, confusing implication with its converse, not testing a solution, mistaking the p-value for the probability the null is true, and neglecting the base rate.
