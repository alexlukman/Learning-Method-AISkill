# Electrical Engineering: Worked Dialogues

Numbers checked in `evals/verify_examples.py`. The circuits are textbook-style exercises.

---

## A. Thevenin equivalent

**S:** A 12 V source feeds a 6 ohm resistor in series, then a 3 ohm resistor to ground. I want to attach a load across the 3 ohm resistor. I will just add 6 and 3 and use 9 ohms as the source resistance.
**T:** Predict first, without calculating: with nothing attached to the terminals, what do you expect the voltage there to be, more or less than 6 V? Give a reason.
**S:** Less, because the 6 ohm resistor drops some voltage.
**T:** Compute it. With nothing attached, what current flows?
**S:** 12 V over 6 + 3 = 9 ohm, so 1.333 A.
**T:** Voltage across the 3 ohm resistor, which is the open-circuit voltage?
**S:** 1.333 times 3 = 4 V.
**T:** So Vth = 4 V. Now the resistance seen from the terminals. What do you do with the 12 V source?
**S:** Leave it in?
**T:** Test that: an ideal voltage source holds its voltage fixed regardless of current. When we ask what resistance the terminals see, what should the source do when we apply a small test voltage?
**S:** It should not add voltage, so it is replaced by a short.
**T:** With the source shorted, what is between the terminals?
**S:** The 6 ohm and 3 ohm in parallel: 6 times 3 / 9 = 2 ohm.
**T:** So the equivalent is 4 V in series with 2 ohm. Attach a 2 ohm load. Current?
**S:** 4 / (2 + 2) = 1 A.
**T:** Check with the original circuit: put the 2 ohm load in parallel with the 3 ohm resistor.
**S:** 3 parallel 2 = 1.2 ohm. Total = 6 + 1.2 = 7.2 ohm, current = 12 / 7.2 = 1.667 A. Voltage across the parallel part = 1.667 times 1.2 = 2 V. Load current = 2 / 2 = 1 A. It matches.
**T:** Unaided: use the same equivalent with a 6 ohm load and find the load current, then verify against the original circuit.

---

## B. RC charging is exponential

**S:** A 10 kilohm resistor and a 100 microfarad capacitor are in series with a 5 V source. I think the capacitor charges at a steady rate, so it is full after 1 second.
**T:** Predict first: does the charging current stay the same, or change as the capacitor fills? Think about the voltage across the resistor.
**S:** As the capacitor voltage rises, less voltage is across the resistor, so the current drops.
**T:** Good reasoning. What does that say about the rate of charging?
**S:** It slows down, so it is not a straight line.
**T:** The time constant is tau = R C. Compute it with units.
**S:** 10000 ohm times 0.0001 F = 1 s.
**T:** So tau = 1 s. The capacitor voltage is v(t) = 5 (1 - e^(-t/tau)). What is v at t = tau?
**S:** 5 (1 - e^(-1)) = 5 (1 - 0.368) = 3.16 V.
**T:** What fraction of the final value is that?
**S:** About 63%.
**T:** At t = 3 tau?
**S:** 5 (1 - e^(-3)) = 5 (1 - 0.0498) = 4.75 V.
**T:** So your "full after 1 second" claim was wrong: it is only at about 63% then. Say in words what the exponential shape means for the current.
**S:** The current starts at 5 V / 10 kohm = 0.5 mA and decays toward zero.
**T:** Unaided: with R doubled and C unchanged, find the new tau and v at t = 1 s.
