# Biomedical Engineering: Misconception Library

Labels: **[Lit]** pattern reported in the physiology or physics education literature (for example misconceptions about circulation and about membrane potentials; specific entries not individually re-verified here); **[H]** practitioner-reported hypothesis. Use the diagnostic to test whether this student holds it.

## B1. Flow through a vessel is proportional to its radius [H]
- **Why:** a linear intuition.
- **Correct:** for steady laminar Poiseuille flow, Q is proportional to r to the fourth power.
- **Diagnostic:** "If the radius drops by 20%, by how much does flow change at the same pressure difference?"
- **Exercise:** compute 0.8^4 = 0.4096, about a 59% drop.
- **Follow-up:** "What does this say about the effect of small narrowings?"

## B2. Blood is used up on its way around the body [Lit]
- **Why:** consumption language.
- **Correct:** the circulation is a closed loop. Blood volume is conserved. Oxygen is delivered and exchanged.
- **Diagnostic:** "Does blood leave the circulation in the tissues?"
- **Exercise:** trace the loop and mark where oxygen content changes.
- **Follow-up:** "What does the left and right heart flow equality say?"

## B3. The equilibrium potential is the membrane potential [Lit/H]
- **Why:** Nernst and resting potential are introduced together.
- **Correct:** the Nernst potential is for one ion. The resting membrane potential depends on several ions and their permeabilities (Goldman equation).
- **Diagnostic:** "The K+ Nernst potential is about -89 mV. Is the resting potential exactly that?"
- **Exercise:** compare with typical resting values, naming the source, and discuss Na+ permeability.
- **Follow-up:** "How would changing permeability shift the resting potential?"

## B4. Ions flow because they have no choice, so concentration gradients alone decide [Lit]
- **Why:** diffusion is introduced first.
- **Correct:** the driving force on an ion combines the concentration gradient and the electrical potential. Equilibrium is where they balance.
- **Diagnostic:** "At the K+ equilibrium potential, is there any K+ movement?"
- **Exercise:** describe net flux and individual movement.
- **Follow-up:** "What happens to the net flux when the membrane potential differs from the equilibrium potential?"

## B5. Bone is a static, rigid, inert material [H]
- **Why:** seen as the "frame".
- **Correct:** bone is living tissue that adapts to load (remodeling) and is viscoelastic and anisotropic.
- **Diagnostic:** "What happens to bone under long-term reduced loading?"
- **Exercise:** discuss stress shielding around an implant.
- **Follow-up:** "How does that affect implant design?"

## B6. A stiffer implant is always better [H]
- **Why:** strength is valued.
- **Correct:** a large mismatch with bone stiffness can cause stress shielding and bone loss. Design trades off strength, stiffness, fatigue and biocompatibility.
- **Diagnostic:** "Name one downside of a much stiffer implant."
- **Exercise:** compare loads shared by bone and implant in parallel.
- **Follow-up:** "How would you choose a material?"

## B7. Signals in a noisy recording can be cleaned with a filter without cost [H]
- **Why:** filters seem to "remove noise".
- **Correct:** filters also change the signal (attenuation, delay, distortion). Overlap of signal and noise bands limits what can be separated.
- **Diagnostic:** "An ECG has 50 or 60 Hz interference. What is the cost of a notch filter?"
- **Exercise:** compare spectra before and after.
- **Follow-up:** "How would sampling rate and aliasing matter?"

## B8. A model that fits a few points is true [H]
- **Why:** fit quality is persuasive.
- **Correct:** a fit shows consistency, not mechanism. Check predictions on new data and assumptions.
- **Diagnostic:** "How would you test a flow model beyond the data you used?"
- **Exercise:** hold out some points.
- **Follow-up:** "What would make you reject the model?"

## B9. Average values are the values for everyone [Lit/H]
- **Why:** textbooks give single numbers.
- **Correct:** physiological parameters vary between individuals, ages and conditions.
- **Diagnostic:** "Is there one blood pressure for all people?"
- **Exercise:** discuss ranges and sources.
- **Follow-up:** "How does variability affect device design requirements?"

## B10. If a device works in a lab, it is safe for patients [H]
- **Why:** engineering success is mistaken for clinical readiness.
- **Correct:** medical devices require risk analysis, standards, clinical evaluation and regulatory review. Failure modes include human factors and long-term effects.
- **Diagnostic:** "Name two things beyond performance that a regulator would ask about."
- **Exercise:** list hazards and mitigations for a simple device concept.
- **Follow-up:** "Whose responsibility is each?"
