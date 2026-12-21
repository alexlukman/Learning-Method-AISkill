# Electrical Engineering: Subject Pedagogy

## 1. Typical scope

Common undergraduate core (MIT 6.002 Circuits and Electronics and 6.003 Signals and Systems are example courses on OCW [verified listings]):

1. **Circuit analysis:** Ohm's law, KCL, KVL, series and parallel, nodal and mesh analysis, superposition, Thevenin and Norton equivalents, maximum power transfer.
2. **Dynamic circuits:** capacitors and inductors, first-order RC and RL transients, second-order RLC.
3. **AC analysis:** sinusoids, phasors, impedance, power (real, reactive, apparent), resonance, filters.
4. **Op-amps:** ideal model, inverting and non-inverting amplifiers, summing, integrators.
5. **Semiconductor devices:** diodes, BJTs, MOSFETs, biasing, small-signal models, amplifiers.
6. **Digital logic:** Boolean algebra, gates, combinational and sequential circuits, finite state machines.
7. **Signals and systems:** convolution, Fourier series and transform, Laplace and z transforms, transfer functions, stability.
8. **Electromagnetics and machines:** fields, transmission lines, introduction to motors and transformers (course dependent).

Ask the course and textbook, and which topic block applies.

## 2. Learning objectives (examples)

- Reduce a resistive network and find all branch currents, checking with KCL and KVL.
- Find a Thevenin equivalent and use it to analyze a load.
- Predict and compute the transient response of a first-order circuit.
- Explain what an ideal op-amp with negative feedback does and why.
- Interpret a transfer function in terms of frequency response.

## 3. Evidence on circuits learning

Research on student understanding of circuits (McDermott and Shaffer 1992 and the DIRECT diagnostic instrument developed by Engelhardt and Beichner 2004) documents persistent misconceptions in DC circuits [citations not re-verified here]. Guided inquiry and predict-observe-explain tasks are common in this literature. Design consequence: use predictions and short conceptual checks before computations (Level C/D). No effect size is claimed. Active learning in general: Freeman 2014 [verified], Level B. AI tutoring for circuits: **no verified controlled evidence**. Kestin 2025 [verified] is the nearest analogue (physics), Level B for this subject.

## 4. Teaching sequence for a new concept (example: Thevenin equivalent)

1. Motivating question: how to analyze many different loads attached to one network?
2. Predict: what does the network look like from the load's terminals?
3. Procedure: open-circuit voltage, then equivalent resistance with sources turned off.
4. Worked example, fully shown, then partly completed, then new.
5. Check: connect a load to both the original and the equivalent and compare.
6. Limits: when does the method not apply? (nonlinear elements)

## 5. Problem-solving framework

1. Redraw and label. Mark reference directions.
2. Simplify (series, parallel, source transformations).
3. Choose a method.
4. Solve symbolically if possible.
5. Substitute numbers with units.
6. Check KCL, KVL, power balance.
7. Interpret, including limiting cases.

## 6. Question ladder (examples)

| Level | Example | Key |
|---|---|---|
| 1 | What is the equivalent resistance of 4 and 2 ohms in series? | 6 ohm |
| 2 | 12 V across 4 and 2 ohms in series. Current? | 2 A |
| 3 | Thevenin equivalent seen by a load across a 3 ohm resistor fed from 12 V through 6 ohm in series. | Vth = 4 V, Rth = 2 ohm |
| 4 | With a 2 ohm load on that equivalent, find the load current. | 1 A |
| 5 | RC circuit with R = 10 kohm, C = 100 uF, 5 V step. Voltage at tau and 3 tau. | tau = 1 s; 3.16 V; 4.75 V |
| 6 | Explain why a first-order low-pass filter has a corner frequency 1/(2 pi R C). | verified symbolically |

## 7. Practice design

Interleave methods (nodal, mesh, Thevenin) in mixed sets without naming the method. Include "predict the effect of changing a component" retrieval. Revisit KCL and KVL in every new topic. Include fault-finding tasks: a circuit that is expected to behave one way, and the student explains symptoms.

## 8. Assessment strategy

- Conceptual predictions with reasons.
- Network problems with a requirement to show checks.
- Transient sketches and time-constant reasoning.
- Debugging items: given measurements, hypothesize the fault.
- Short explanations of why a model is valid.

## 9. Common learning difficulties

Treating current as used up, confusing voltage with current, ignoring the closed loop, applying series and parallel rules to wrong configurations, sign errors from unmarked reference directions, and phasor and time-domain mix-ups. See the misconception library.
