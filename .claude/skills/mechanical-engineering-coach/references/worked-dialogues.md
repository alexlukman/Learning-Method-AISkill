# Mechanical Engineering: Worked Dialogues

Numbers checked in `evals/verify_examples.py`. The beam and rod are textbook-style exercises, not real designs.

---

## A. Reactions of a simply supported beam

**S:** A 6 m beam is simply supported at A and B. A 12 kN load acts 2 m from A. The two supports share it equally, so each reaction is 6 kN.
**T:** Predict first, without calculating: the load sits closer to A. Which support do you expect to carry more, and why?
**S:** A, because it is closer.
**T:** That contradicts "equally", so test it. Draw the beam and mark A at 0 m, the load at 2 m, B at 6 m, with R_A and R_B upward. Write the equations of equilibrium you will use.
**S:** Sum of vertical forces is zero, and the sum of moments about one point is zero.
**T:** Take moments about A. Counterclockwise positive. Which forces have a moment about A?
**S:** The 12 kN load acts downward at 2 m, giving -12 times 2 = -24 kN m. R_B acts upward at 6 m, giving +6 R_B. R_A has zero moment about A.
**T:** Solve.
**S:** 6 R_B - 24 = 0, so R_B = 4 kN.
**T:** Now the vertical equation.
**S:** R_A + R_B - 12 = 0, so R_A = 8 kN.
**T:** Check by taking moments about B.
**S:** R_A times 6 = 8 times 6 = 48 kN m counterclockwise, and the load times 4 m = 12 times 4 = 48 kN m clockwise. They balance.
**T:** Say what the answer means for your first guess.
**S:** The closer support carries more. The 6 kN guess was wrong.
**T:** Unaided: move the load to 4 m from A, compute both reactions, and predict before calculating which support carries more.

---

## B. Axial stress in a rod

**S:** A 10 kN pull on a 20 mm diameter steel rod gives a stress of 10 kN divided by 20 mm, so 0.5 kN/mm.
**T:** Check the units. Is stress a force per length or a force per what?
**S:** Per area.
**T:** So what do you need to compute first?
**S:** The cross-sectional area, a circle with diameter 20 mm. Area = pi times d squared over 4 = pi times 400 / 4 = 314 mm^2.
**T:** Good. Now stress with consistent units. Convert 10 kN to newtons first.
**S:** 10000 N / 314.16 mm^2 = 31.8 N/mm^2.
**T:** N per mm^2 equals which familiar unit?
**S:** MPa. So 31.8 MPa.
**T:** Sanity check: is that large or small compared with a typical yield strength of structural steel? Say which typical value you use and that it is approximate.
**S:** A typical yield is a few hundred MPa, say 250 MPa. So 31.8 MPa is well below it.
**T:** Then a rough ratio of strength to stress is 250 / 31.8, about 7.9. This is only an illustration. Real design needs specified materials, loads and codes. Unaided: what happens to the stress if the diameter is halved, and by what factor?
