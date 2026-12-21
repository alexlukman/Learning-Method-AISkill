# Biomedical Engineering: Subject Pedagogy

## 1. Typical scope

Biomedical engineering programs vary widely. A common core:

1. **Physiology for engineers:** cardiovascular, respiratory, renal, nervous, musculoskeletal systems, cell physiology.
2. **Biomechanics:** tissue mechanics, gait and joint loading, stress and strain in bone and soft tissue, viscoelasticity.
3. **Biofluid mechanics and transport:** blood flow, Poiseuille flow, pulsatile flow, diffusion, mass transport, compartment models.
4. **Bioelectricity:** membrane potentials, the Nernst and Goldman equations, Hodgkin-Huxley models, ECG and EMG.
5. **Biomaterials:** polymers, metals and ceramics in the body, biocompatibility, degradation.
6. **Biosignals and instrumentation:** sensors, amplifiers, filtering, sampling, noise.
7. **Medical imaging and devices:** principles of X-ray, ultrasound, MRI, and device design basics.
8. **Design, ethics and regulation:** design process, risk, standards, ethics.

Ask the course, the textbook and the track (cellular, mechanics, electrical, devices).

## 2. Learning objectives (examples)

- Apply Poiseuille's law to explain how a change in vessel radius changes flow.
- Compute a Nernst potential and explain what it means for a cell.
- Model a physiological system with a simple physical analogue and state its limits.
- Explain a biosignal chain from sensor to filtered output.
- Discuss a design problem including ethical and regulatory constraints.

## 3. Evidence base

The field uses challenge-based learning. The VaNTH Engineering Research Center produced "How People Learn" based challenge-based instruction for bioengineering [reported in the engineering education literature, not re-verified here]. Controlled evidence on its effect is limited. Treat this as Level C/D design guidance. The general evidence for active learning in STEM (Freeman 2014 [verified citation]) is Level B. There is **no verified evidence for AI tutoring in biomedical engineering**. The Kestin 2025 physics tutor study [verified citation] is the nearest analogue and is Level B for the quantitative parts only. Clinical or biological claims need sources, and should come from reliable textbooks or references rather than a tutor's memory.

## 4. Teaching sequence for a new concept (example: Poiseuille flow)

1. Biological context: why is narrowing of an artery a concern for flow?
2. Predict: if the radius shrinks by 20%, does the flow drop by 20%, by more or by less?
3. Model: steady laminar flow of a Newtonian fluid in a rigid circular tube. Name the assumptions.
4. Equation: Q is proportional to the pressure difference times r to the fourth, divided by viscosity times length.
5. Compute: the ratio (0.8)^4 = 0.4096.
6. Interpret: about a 59% drop. Then discuss how real vessels violate the assumptions (elastic walls, pulsatile flow, blood is non-Newtonian in small vessels).
7. Twin problem: change the length or the pressure difference.

## 5. Problem-solving framework

1. Identify the system and the question in biological terms.
2. Choose a model and list assumptions.
3. Write the governing relation symbolically.
4. Substitute with units and typical values (named).
5. Check units and physiological plausibility.
6. Interpret and name what the model neglects.

## 6. Question ladder (examples)

| Level | Example | Key |
|---|---|---|
| 1 | What does the heart's left ventricle pump into? | the aorta |
| 2 | In Poiseuille flow, how does Q depend on radius? | proportional to r^4 |
| 3 | The radius shrinks to 80% with the same pressure difference. New flow as a fraction of the old. | 0.4096 |
| 4 | K+ concentrations 140 mM inside and 5 mM outside at 37 C. Nernst potential. | about -89 mV |
| 5 | Explain why raising extracellular K+ makes the K+ equilibrium potential less negative. | log ratio changes |
| 6 | Argue what a Poiseuille model leaves out when applied to a real artery. | elasticity, pulsatility, non-Newtonian blood, non-uniform geometry |

## 7. Practice design

Interleave physiology, mechanics, transport and electrical problems in mixed sets. Use retrieval practice for anatomy and physiology vocabulary and for equations' assumptions. Revisit conserved ideas (mass, energy, charge) in each new system.

## 8. Assessment strategy

- Predictions with reasons before calculation.
- Calculations with units and plausibility checks.
- "What does the model neglect?" items.
- Short design or ethics case discussions, graded on reasoning, not on a single right answer.

## 9. Common learning difficulties

Switching between biology and physics vocabularies, treating a living system as an ideal device, memorizing physiology without mechanism, and applying equations outside their assumptions. See the misconception library.
