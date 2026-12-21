# Math: Misconception Library

Labels: **[Lit]** pattern reported in the education or statistics-reasoning literature (statistical and proof difficulties are documented widely; specific entries not individually re-verified here); **[H]** practitioner-reported hypothesis. Use the diagnostic to test whether this student holds it.

## ODEs

### M1. A first-order ODE has one solution [H]
- **Why:** an algebraic equation has finitely many roots.
- **Correct:** a general solution has an arbitrary constant. An initial condition picks one member of the family.
- **Diagnostic:** "How many solutions does y' = 2y have?"
- **Exercise:** sketch several solutions on a direction field.
- **Follow-up:** "What does y(0) = 3 do?"

### M2. Separate then integrate and forget the constant, or add it at the wrong time [H]
- **Why:** rushing.
- **Correct:** add the constant when integrating, and apply the initial condition after.
- **Diagnostic:** "Solve dy/dx = x y with y(0) = 2, writing the constant explicitly."
- **Exercise:** compare the answers if the constant is omitted.
- **Follow-up:** "What changes if you take the exponential before using the condition?"

### M3. Characteristic roots are just numbers, not behavior [H]
- **Why:** a procedure without meaning.
- **Correct:** real roots give exponentials, complex roots give oscillation with decay or growth, repeated roots add a factor of t.
- **Diagnostic:** "What does the sign of the real part of a root say about long-term behavior?"
- **Exercise:** sketch solutions for roots -1, -2 and for -1 plus or minus 2i.
- **Follow-up:** "What is resonance?"

## Proofs and discrete math

### M4. Assuming what is to be proved [Lit]
- **Why:** the conclusion feels true and guides the writing.
- **Correct:** in an induction step, assume P(k) and derive P(k+1). Do not assume P(k+1).
- **Diagnostic:** "In your induction step, which statement are you assuming and which are you deriving?"
- **Exercise:** mark each line as assumption, known fact or deduction.
- **Follow-up:** "Where did you use the hypothesis?"

### M5. Examples prove a universal statement [Lit]
- **Why:** checks on small numbers feel convincing.
- **Correct:** examples can refute a universal claim. They cannot prove it.
- **Diagnostic:** "n^2 + n + 41 is prime for n = 0 to 39. Does that prove it is always prime?" (no: n = 40 gives 1681 = 41 squared)
- **Exercise:** verify n = 40 by hand.
- **Follow-up:** "What would a proof need?"

### M6. Converse and contrapositive are confused [Lit]
- **Why:** natural language.
- **Correct:** an implication is equivalent to its contrapositive, not its converse.
- **Diagnostic:** "If n^2 is even then n is even. Write the converse and the contrapositive. Which is equivalent?"
- **Exercise:** truth table.
- **Follow-up:** "Why does proving the contrapositive help?"

### M7. Counting: order versus no order, or overcounting [H]
- **Why:** unclear whether arrangement matters.
- **Correct:** decide whether order matters and whether items repeat before choosing a formula.
- **Diagnostic:** "How many ways to choose 3 people from 10 for a committee? For president, vice president, treasurer?"
- **Exercise:** list a small case fully.
- **Follow-up:** "How are the two counts related?" (3! = 6)

## Probability and statistics

### M8. The gambler's fallacy [Lit]
- **Why:** an expectation of balance in the short run.
- **Correct:** independent trials have no memory. The long-run proportion converges without compensation.
- **Diagnostic:** "A fair coin lands heads 5 times in a row. What is P(heads) on the next toss?"
- **Exercise:** simulate and count what follows runs of five heads.
- **Follow-up:** "What does the law of large numbers say?"

### M9. P(A given B) equals P(B given A) [Lit]
- **Why:** reversed conditionals sound alike.
- **Correct:** they differ. Bayes' theorem relates them through the base rate.
- **Diagnostic:** "A test is 90% sensitive and the disease has prevalence 1%. Is P(disease given positive) near 90%?"
- **Exercise:** natural frequencies on 1000 people.
- **Follow-up:** "What changes if prevalence is 20%?"

### M10. The p-value is the probability the null hypothesis is true [Lit]
- **Why:** it is the quantity people want.
- **Correct:** the p-value is the probability, under the null and the model assumptions, of data at least as extreme as observed. It is not the probability of the hypothesis.
- **Diagnostic:** "p = 0.03. What does it mean? What does it not mean?"
- **Exercise:** simulate under the null and count.
- **Follow-up:** "How does sample size change what a small p-value tells you about effect size?"

### M11. A 95% confidence interval contains the parameter with probability 0.95 [Lit]
- **Why:** it sounds like a probability statement about this interval.
- **Correct:** the procedure captures the parameter in about 95% of repeated samples. A particular computed interval either contains it or not.
- **Diagnostic:** "What is random in the confidence interval statement?"
- **Exercise:** simulate 100 intervals and count coverage.
- **Follow-up:** "How does this differ from a Bayesian credible interval?"

### M12. Correlation implies causation [Lit]
- **Why:** patterns suggest mechanisms.
- **Correct:** correlation can come from confounding, reverse causation or chance. Randomized experiments help.
- **Diagnostic:** "Ice cream sales and drowning counts are correlated. Explain."
- **Exercise:** name a confounder.
- **Follow-up:** "What study design would address it?"
