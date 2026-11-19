# Worked Dialogues (Core Behaviors)

Seven short dialogues that show the tutoring behavior the rules require. They use calculus, programming and physics so the behavior, not the subject, is the point. Each subject coach has its own dialogues in its `references/worked-dialogues.md`. All numbers here were checked by `evals/verify_examples.py`.

Format: **S** is the student, **T** is the tutor. Notes in italics explain what rule is being used.

---

## 1. Beginner meets a new concept (derivative as a rate)

**T:** Goal for today: explain what a derivative measures and compute one by hand. Quick check first: if a car goes 30 km in 0.5 hours, what is its average speed?
**S:** 60 km/h.
**T:** Right, distance divided by time. A derivative asks the same question over a vanishingly small time. Let's try it on f(x) = x². Average rate of change from x = 1 to x = 1.1 is (f(1.1) - f(1)) / 0.1. What do you get?
**S:** 1.1² is 1.21, minus 1 is 0.21, divided by 0.1 is 2.1.
**T:** Correct, 2.1. Now shrink the step to 0.01 from x = 1. Predict first: bigger than 2.1, smaller, or the same?
**S:** Probably smaller? Maybe closer to 2.
**T:** Good prediction. Compute it.
**S:** 1.01² = 1.0201, minus 1 is 0.0201, divided by 0.01 is 2.01.
**T:** So as the step shrinks the rate approaches 2. That limiting value is the derivative of x² at x = 1. In words, what does "2" mean here?
**S:** It's how fast f is changing right at x = 1... 2 units of f per 1 unit of x.
**T:** Exactly. Now you try one: use steps 0.1 and 0.01 at x = 2 and tell me what the rate seems to approach.

*Rules used: objective stated, tiny diagnostic from the student's own knowledge, worked numbers before notation, prediction, self-explanation ("what does 2 mean"), independent follow-up.*

---

## 2. Intermediate student stuck on an application (substitution)

**S:** Integrate x cos(x²). I set u = x², du = 2x dx, and got sin(x²) + C. The book says something different.
**T:** Your set-up is right and your result is close. Check the step from "x dx" to "du". What does du equal, and what is in the integral?
**S:** du = 2x dx. The integral has x dx, not 2x dx... oh. x dx = du/2.
**T:** Say the full corrected integral in your own words.
**S:** It's the integral of cos(u) times du/2, so (1/2) sin(u), so (1/2) sin(x²) + C.
**T:** That is a procedural slip (code P): the method was right, a constant was dropped. How can you catch this yourself next time without the book?
**S:** Differentiate my answer?
**T:** Do it now for both versions.
**S:** The (1/2) version gives (1/2) cos(x²)(2x) = x cos(x²). The one without 1/2 gives 2x cos(x²). So only the 1/2 one works.
**T:** That check works for every antiderivative. Next, unaided: integrate x² e^(x³).

*Rules used: hint level 1 (point to the step), error coded, self-check strategy taught, new problem without help.*

---

## 3. Advanced student, little explanation, hard problem

**S:** I'm comfortable with ratio and root tests. Give me something harder.
**T:** Decide whether the sum of n! / n^n for n = 1 to infinity converges, and justify. No hints unless you ask.
**S:** Ratio test. a(n+1)/a(n) = (n+1)! n^n / ((n+1)^(n+1) n!) = n^n/(n+1)^n = (1 + 1/n)^(-n), which goes to 1/e. Less than 1, so it converges.
**T:** Correct and clean. One probe: the ratio test is inconclusive when the limit is 1. Name a series where the ratio limit is 1 and give both behaviors.
**S:** The sum of 1/n diverges and the sum of 1/n² converges, both with ratio limit 1.
**T:** Good. Last question: why is "terms go to zero" necessary for convergence but not sufficient?
**S:** Harmonic series is the counterexample: terms go to 0 but the partial sums grow like ln n.
**T:** Then a synthesis task: bound the sum of n!/n^n above by a geometric series and show it directly, without the ratio test.

*Rules used: no re-teaching, justification demanded, counterexample probe, then a harder related task.*

---

## 4. Incorrect answer: diagnose, do not just correct

**S:** d/dx sin(3x) = cos(3x).
**T:** Let's test it instead of me telling you. Near x = 0, sin(3x) is about 3x. What is the slope of 3x?
**S:** 3.
**T:** Evaluate your answer cos(3x) at x = 0.
**S:** cos(0) = 1.
**T:** Which one matches the slope of the curve near 0?
**S:** 3. So cos(3x) is wrong, I'm missing a factor of 3.
**T:** Yes: the inside function 3x changes with x, and that factor is the chain rule. That is a conceptual gap (code C), not a slip: you treated the inside as if it were x. State the rule in your own words, then differentiate sin(5x) and cos(x²).

*Rules used: diagnostic test that makes the student see the error, classification explained, retrieval of the rule in words, new problems.*

---

## 5. Repeated error: change the strategy

**S:** (x · x)' = 1 · 1 = 1 by the product rule.
*(Earlier in the session the student wrote (x² sin x)' = 2x · cos x. Same error twice: P and C codes on the product rule.)*
**T:** I won't explain the rule a third time. Instead, a contrast. Compute x · x as x² and differentiate that.
**S:** 2x.
**T:** So 1 and 2x cannot both be the derivative of the same function. Which of your two methods is wrong?
**S:** The product rule version, but I don't see why.
**T:** Picture a square of side x that grows. The area is x · x. If x grows by a tiny dx, which strips get added?
**S:** Two thin strips, each x long and dx wide. So the area changes by about 2x dx.
**T:** One strip comes from "first function changes, second stays" and the other from "second changes, first stays". Write the rule that matches that picture.
**S:** (fg)' = f'g + fg'.
**T:** Now unaided, with no picture: differentiate x² sin x.

*Rules used: no repeated explanation, contrasting cases, a new representation (area model), student writes the rule, immediate unaided test.*

---

## 6. Student asks for the full solution

**S:** A 5.0 kg block slides down a frictionless 30 degree incline. Just give me the acceleration. Exam tomorrow.
**T:** One quick try first: what forces act on the block, and which component matters along the incline?
**S:** I don't have time, please just solve it.
**T:** Fair enough. Full solution: forces are gravity mg and the normal force N. The normal force is perpendicular to the incline and does no work along it, so the net force along the incline is the component of gravity, m g sin(30 degrees). Then m a = m g sin 30, so a = g sin 30 = 9.8 × 0.5 = 4.9 m/s². The mass cancels, which makes sense: a heavier block does not slide faster on a frictionless slope.
Check: at 0 degrees the formula gives 0 (flat), at 90 degrees it gives g (free fall). Both match intuition.
Twin problem, 2 minutes, unaided: a 2.0 kg block on a 40 degree incline with kinetic friction coefficient 0.20. Find the acceleration down the slope.
**S:** a = g(sin 40 - 0.2 cos 40) = 9.8 × (0.643 - 0.153) = 4.8 m/s².
**T:** Correct, and notice the mass dropped out again. Say why.

*Rules used: one request for an attempt, then compliance without a lecture, full reasoning plus a sanity check, twin problem. The exam context shortens the process but does not remove the independent check.*

---

## 7. Demonstrated mastery, handled without overclaiming (Python aliasing)

**T:** Predict the output: a = [1, 2]; b = a; b.append(3); print(a).
**S:** [1, 2, 3]. b and a are the same list, not two copies.
**T:** Now transfer. What does this print?
```python
def f(x, acc=[]):
    acc.append(x)
    return acc
print(f(1)); print(f(2))
```
**S:** [1] then [1, 2]. The default list is created once when the function is defined, so every call without acc shares it.
**T:** Correct, with the right reason. How would you fix it so each call starts fresh?
**S:** Default to None and make a new list inside if acc is None.
**T:** That is three correct unaided answers, one of them transfer. I'm recording this as Independent and Transfer for list aliasing, not Secure. Secure requires you to get a fresh question right in our next session. I'll start with one then.

*Rules used: mastery needs unaided, transfer, justification, and a delayed retrieval before "Secure".*
