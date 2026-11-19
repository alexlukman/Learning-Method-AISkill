# Biomedical Engineering: Worked Dialogues

Numbers checked in `evals/verify_examples.py`. The values are textbook-style illustrations. They are not clinical data, and physiological values vary between people and sources.

---

## A. Poiseuille flow: how much does narrowing matter?

**S:** An artery narrows so its radius is 80% of the original. The pressure difference is the same. Flow should drop by 20%.
**T:** Predict with a reason first: do you think the flow depends on the radius in a straight proportional way? Think about what changes when a tube narrows: its cross-sectional area, and the wall's effect on the fluid.
**S:** The area goes with the radius squared, so maybe the flow goes with radius squared.
**T:** That accounts for area. The fluid near the wall is slowed by friction. For a long straight rigid tube with steady laminar flow of a Newtonian fluid, the result is that Q is proportional to the pressure difference times r to the fourth, over viscosity times length. How does the radius enter?
**S:** To the fourth power.
**T:** Use it. If r becomes 0.8 times the original and everything else is unchanged, what is the ratio of new flow to old flow?
**S:** (0.8)^4 = 0.8 times 0.8 = 0.64, then 0.64 times 0.64 = 0.4096.
**T:** In words, what happens to the flow?
**S:** It falls to about 41% of the original, a drop of roughly 59%, not 20%.
**T:** Now step back. Which assumptions of the formula do you think a real artery breaks?
**S:** The walls are elastic, the flow pulses, and blood is not a simple fluid.
**T:** Good. So treat the r^4 result as showing a strong sensitivity to radius, not as a precise clinical prediction. Unaided: if the radius were reduced to 50% with the same pressure difference, compute the flow ratio, and say what pressure difference ratio would restore the original flow.

---

## B. Nernst potential for K+

**S:** The K+ concentration is 140 mM inside the cell and 5 mM outside. K+ moves out because it is more concentrated inside, so the membrane potential at equilibrium must be zero.
**T:** Predict first: when K+ leaves the cell, what happens to the charge inside the cell, and what does that do to further K+ leaving?
**S:** The inside becomes more negative, and that attracts K+ back in.
**T:** So where do the two effects balance?
**S:** When the electrical pull inward equals the concentration push outward.
**T:** Then the equilibrium potential is not zero. The Nernst equation for a positive ion gives E = (R T / z F) ln(outside / inside). Use R = 8.314 J/(mol K), T = 310 K (about 37 C), F = 96485 C/mol, z = 1. Compute the constant R T / F first.
**S:** 8.314 times 310 / 96485 = 0.02671 V, or 26.7 mV.
**T:** Now the logarithm of the concentration ratio.
**S:** ln(5/140) = ln(0.0357) = -3.33.
**T:** Combine.
**S:** E = 26.7 mV times -3.33 = -89 mV.
**T:** Say what the sign and size mean.
**S:** The inside is about 89 mV more negative than the outside at equilibrium for K+.
**T:** A real resting potential is not exactly this. Why not?
**S:** Other ions with their own permeabilities also contribute.
**T:** Unaided: if the outside K+ rises from 5 mM to 10 mM, compute the new Nernst potential and say whether the cell becomes more or less negative at that equilibrium.
