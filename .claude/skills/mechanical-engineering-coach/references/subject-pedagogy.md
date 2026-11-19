# Mechanical Engineering: Subject Pedagogy

## 1. Typical scope

Common undergraduate core:

1. **Statics:** vectors, equilibrium of particles and rigid bodies, trusses, frames, friction, centroids, moments of inertia.
2. **Dynamics:** kinematics and kinetics of particles and rigid bodies, work and energy, impulse and momentum, vibrations.
3. **Mechanics of materials:** stress and strain, axial loading, torsion, bending, shear, combined loading, deflection, column buckling, Mohr's circle, failure criteria.
4. **Thermodynamics:** properties, first and second laws, cycles (Rankine, Brayton, Otto), entropy.
5. **Fluid mechanics:** statics, continuity, Bernoulli, momentum, pipe flow, dimensional analysis.
6. **Heat transfer:** conduction, convection, radiation, heat exchangers.
7. **Machine design:** shafts, bearings, gears, fasteners, fatigue.
8. **Engineering graphics and CAD**, manufacturing basics, control basics.

Ask the course, the textbook and the unit system (SI is the default here).

## 2. Learning objectives (examples)

- Draw a correct free-body diagram and write the equilibrium equations.
- Compute axial stress, bending stress and a safety factor, and interpret them.
- Apply the first law to a control volume and state the assumptions.
- Choose between a force method and an energy method.
- State the assumptions behind a formula and when it fails.

## 3. Modeling as the core skill

Engineering problems are not given as clean equations. The student chooses a model: the system boundary, the supports, the loads, the idealizations. Weak modeling is a main source of error. The skill therefore asks "what did you assume and what would break it?" for every problem. This is a design principle (Level D), consistent with engineering education practice. A formal effect size for it was not verified here.

## 4. Evidence base for engineering education

- Active learning improves outcomes in STEM courses in aggregate (Freeman et al. 2014, a meta-analysis that includes engineering) [verified citation]. Level B.
- Reviews of engineering education research support active, problem-based and project-based approaches in general, but results vary by implementation. Specific reviews were not verified here, so treat as Level C.
- Direct controlled evidence for AI tutoring in statics, mechanics of materials or thermodynamics: **none verified**. The Kestin 2025 physics tutor study (verified citation) is the nearest direct analogue and is Level B for engineering mechanics.

## 5. Teaching sequence for a new concept (example: bending)

1. Physical picture: a loaded beam, where it is tight and where it is compressed.
2. Equilibrium of the whole beam (reactions), then of a cut section (internal shear and moment).
3. Stress distribution from the moment, with units.
4. Compute a maximum stress and a safety factor against a stated strength.
5. Failure modes and design changes (section size, material).
6. Twin problem with different support or load.

## 6. Problem-solving framework

1. Understand what is being asked and the physical context.
2. Sketch, define the system and the sign convention.
3. State assumptions.
4. Choose principles and write equations symbolically.
5. Substitute numbers with units.
6. Check: units, magnitude, limits and a second method.
7. Interpret the result for the design question.

## 7. Question ladder (examples)

| Level | Example | Key |
|---|---|---|
| 1 | What is the SI unit of stress? | pascal (N/m^2) |
| 2 | A 10 kN force acts on a 20 mm diameter rod in tension. Axial stress? | about 31.8 MPa |
| 3 | Simply supported beam, 6 m span, 12 kN load 2 m from support A. Find reactions. | R_A = 8 kN, R_B = 4 kN |
| 4 | For the same beam, maximum bending moment? | 16 kN m at the load |
| 5 | Compare a solid and a hollow shaft of equal mass in torsion. | verified by calculation |
| 6 | Explain, with limits, why a thin long column fails by buckling at a lower load than the crushing load. | Euler buckling |

## 8. Practice design

Interleave statics, strength and energy problems in mixed sets. Include "what did you assume?" prompts. Include unit-check and sanity-check retrieval. Return to earlier concepts (equilibrium) when they appear inside new topics.

## 9. Assessment strategy

- Free-body diagram checks.
- Modeling questions: which assumptions and why.
- Symbolic derivations and numeric problems.
- Error analysis: a worked solution with a sign or unit error.
- Interpretation questions about safety and design.

## 10. Common learning difficulties

Poor free-body diagrams, sign convention errors, unit errors (kN versus N, mm versus m, MPa versus Pa), treating formulas as universal, and not checking reasonableness. See the misconception library.
