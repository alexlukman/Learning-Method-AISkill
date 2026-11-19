# Calculus: Worked Dialogues

Core behaviors are in `learning-coach-core/references/worked-dialogues.md`. These two show calculus-specific moves. Numbers are checked in `evals/verify_examples.py`.

---

## A. Related rates: differentiate before substituting

**S:** A 5 m ladder leans on a wall. The base slides away at 0.5 m/s. How fast is the top moving down when the base is 3 m from the wall? I put x = 3 and y = 4 into x^2 + y^2 = 25, differentiated, and got 0 = 0.
**T:** Good setup, and the 0 = 0 tells us exactly where it went wrong. After you substitute x = 3, what does the term x^2 become, and what is its derivative?
**S:** 9, a constant, so the derivative is 0. Oh, x changes in time.
**T:** Right: this is a method-order error (code P). Start again from x^2 + y^2 = 25 while x and y are still variables of t. Differentiate both sides with respect to t.
**S:** 2x dx/dt + 2y dy/dt = 0.
**T:** Now substitute x = 3, y = 4, dx/dt = 0.5.
**S:** 6(0.5) + 8 dy/dt = 0, so dy/dt = -3/8 = -0.375 m/s.
**T:** Interpret the sign and check plausibility.
**S:** Negative means the top is moving down. When the base is near the wall the top barely moves, and as it gets lower it moves faster, so 0.375 m/s at x = 3 seems reasonable.
**T:** Next problem, unaided: a balloon's radius grows at 2 cm/s. How fast is the volume growing when r = 5 cm?

---

## B. Series: terms tending to zero is not enough

**S:** The sum of 1/n converges because 1/n goes to 0.
**T:** Test that claim with partial sums. Compute 1 + 1/2. Then 1/3 + 1/4. Which is bigger, 1/3 + 1/4 or 1/2?
**S:** 1/3 + 1/4 = 7/12, bigger than 1/2.
**T:** Now 1/5 + 1/6 + 1/7 + 1/8, which has four terms each at least 1/8.
**S:** At least 4 times 1/8, which is 1/2.
**T:** If this continues, what happens to the partial sums?
**S:** Each group adds at least 1/2, and there are infinitely many groups, so the sum grows without bound. It diverges.
**T:** Correct. That is a conceptual error (code C): "terms go to 0" is necessary, not sufficient. Now say the correct statement of the divergence test.
**S:** If the terms do not go to 0 the series diverges. If they do go to 0, I learn nothing.
**T:** Good. Unaided: classify the sum of 1/n^2 and the sum of 1/(n ln n) from n = 2, and name the test you use for each.
