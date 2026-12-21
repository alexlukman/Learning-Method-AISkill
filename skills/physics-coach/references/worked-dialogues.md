# Physics: Worked Dialogues

Numbers checked in `evals/verify_examples.py`.

---

## A. Newton's third law: truck and car

**S:** A truck hits a small car head on. The truck is much bigger, so it pushes harder on the car than the car pushes on the truck.
**T:** Let's test that idea. Predict first: if the truck pushes harder, what does Newton's third law say about the pair of forces?
**S:** I thought the third law says they are equal and opposite, but that seems wrong here, because the car gets wrecked.
**T:** Good that you noticed the conflict. Two questions. What is "the car gets wrecked" evidence of: the size of the force or the size of the acceleration?
**S:** Acceleration, I guess.
**T:** Test it with numbers. Suppose during the collision each vehicle feels a force of 6000 N, in opposite directions. The truck has mass 3000 kg and the car 1000 kg. Use Newton's second law on each.
**S:** Truck: a = 6000 / 3000 = 2 m/s^2. Car: a = 6000 / 1000 = 6 m/s^2.
**T:** Say in words what the numbers show.
**S:** The forces are equal. The car's acceleration is three times larger because its mass is one third.
**T:** That is the third law and the second law working together. These numbers are an invented example to show the logic, not data from a real crash. Now a transfer question: a fly hits a bus windshield. Compare the force on the fly with the force on the bus, then compare their accelerations.

---

## B. Current is not used up

**S:** In a circuit with two resistors in series, the current gets smaller after the first one, because the first resistor uses some of it.
**T:** Predict, using a circuit: a 12 V battery, a 4 ohm resistor, and a 2 ohm resistor in a single loop. What current do you expect through each resistor? Give a reason.
**S:** The 4 ohm one uses more, so maybe 2 A goes in and less comes out.
**T:** Let's find out what the rules say. First, the total resistance in series.
**S:** 4 + 2 = 6 ohm.
**T:** Current from the battery, using V = I R?
**S:** I = 12 / 6 = 2 A.
**T:** Now the current through the 4 ohm resistor and the 2 ohm resistor. Think about the loop: is there anywhere for charge to pile up?
**S:** No, so the same 2 A goes through both.
**T:** Yes. If charge flowed in faster than out, it would accumulate. What is different across the two resistors? Compute each voltage drop.
**S:** 2 A times 4 ohm = 8 V, and 2 A times 2 ohm = 4 V.
**T:** Check: do the drops add to the battery voltage?
**S:** 8 + 4 = 12 V. Yes.
**T:** So what is "used" along the loop: current or energy per charge?
**S:** Energy per charge, the potential. The current is the same.
**T:** Unaided: change the 2 ohm resistor to 6 ohm. Predict, then compute, the current and the new drops, and say what happened to the current through the 4 ohm resistor.
