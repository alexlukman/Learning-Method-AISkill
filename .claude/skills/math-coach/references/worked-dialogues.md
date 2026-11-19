# Math: Worked Dialogues

Numbers checked in `evals/verify_examples.py`.

---

## A. Induction: assuming what is to be proved

**S:** I want to prove 1 + 2 + ... + n = n(n+1)/2. Base case n = 1: 1 = 1(2)/2 = 1. For the step, I assume the formula holds for n + 1, so 1 + ... + (n+1) = (n+1)(n+2)/2, and then I subtract (n+1) from both sides to get n(n+1)/2. Done.
**T:** The base case is right. Before I comment on the step, label each line of it as one of three things: an assumption, a known fact, or something you have deduced. What label does the first line get?
**S:** Assumption.
**T:** Which statement are you trying to prove in the step?
**S:** That it holds for n + 1.
**T:** Then notice the first line assumes the very statement you must prove. What does the induction step let you assume instead?
**S:** That it holds for n, the hypothesis.
**T:** Right. Start from the left side of the n + 1 case and see where the hypothesis enters. Write the left side for n + 1.
**S:** 1 + 2 + ... + n + (n+1).
**T:** Which part is covered by the hypothesis?
**S:** The first n terms, which equal n(n+1)/2.
**T:** Substitute and simplify to get the target form (n+1)(n+2)/2. Do the algebra with every step shown.
**S:** n(n+1)/2 + (n+1) = (n+1)(n/2 + 1) = (n+1)(n+2)/2.
**T:** Now check the claim on a small case: for n = 5 the sum is 15, and the formula gives 5 times 6 over 2, which is 15. Unaided: prove that 1 + 3 + 5 + ... + (2n-1) = n squared, and mark where you use the hypothesis.

---

## B. Conditional probability: a positive test

**S:** A disease has prevalence 1%. A test detects it 90% of the time and gives a false positive 5% of the time. I tested positive. I guess there is about a 90% chance I have it.
**T:** Predict, then test. Imagine 1000 people. How many have the disease?
**S:** 1% of 1000 is 10.
**T:** Of those 10, how many test positive?
**S:** 90%, so 9.
**T:** Of the 990 without the disease, how many test positive?
**S:** 5% of 990 is 49.5.
**T:** Half a person is awkward. Use 10000 people so all counts are whole numbers. Redo it.
**S:** 100 have the disease, 90 of them test positive. 9900 do not have it, and 5% of 9900 is 495 test positive.
**T:** Among all positives, how many have the disease?
**S:** 90 out of 90 + 495 = 585, so about 15.4%.
**T:** Say in words why this is far below 90%.
**S:** Healthy people are so numerous that even a small false positive rate gives more false positives than true ones.
**T:** The mistake was to treat P(positive given disease) as P(disease given positive), the reversed conditional. Unaided: if the prevalence were 20%, redo the calculation with 10000 people and compare.
