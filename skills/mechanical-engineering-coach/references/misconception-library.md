# Mechanical Engineering: Misconception Library

Labels: **[Lit]** pattern reported in the engineering education or physics education literature (the statics and mechanics-of-materials concept inventory literature documents several; specific entries not individually re-verified here); **[H]** practitioner-reported hypothesis. Use the diagnostic to test whether this student holds it.

## ME1. Drawing forces without a free-body diagram, or including forces the body exerts [Lit/H]
- **Why:** mixing forces on and by the body.
- **Correct:** a free-body diagram shows only external forces acting on the chosen body.
- **Diagnostic:** "Draw the forces on the beam only. Which forces belong to the supports and which are loads?"
- **Exercise:** redraw after isolating a different part.
- **Follow-up:** "What happens to the diagram if you cut the beam in the middle?"

## ME2. Reactions at a support always equal the load [H]
- **Why:** true in simple vertical cases.
- **Correct:** reactions depend on geometry. With a load closer to one support, that support carries more.
- **Diagnostic:** "6 m beam, 12 kN load 2 m from A. Is each reaction 6 kN?"
- **Exercise:** take moments about A and B, and check the force sum.
- **Follow-up:** "What if the load is at the midspan?"

## ME3. Stress and force are interchangeable [H]
- **Why:** both are described as "how hard".
- **Correct:** stress is force per area. The same force gives higher stress on a smaller area.
- **Diagnostic:** "Same 10 kN on rods of 10 mm and 20 mm diameter. Compare stresses."
- **Exercise:** compute both (the smaller rod has four times the stress).
- **Follow-up:** "How does that affect a safety factor?"

## ME4. Units can be mixed if the number looks right [H]
- **Why:** rushing.
- **Correct:** convert everything to one consistent system before substituting. N with mm gives MPa. N with m gives Pa.
- **Diagnostic:** "10 kN on 314 mm^2. Stress in MPa?"
- **Exercise:** convert both ways and compare.
- **Follow-up:** "How does a unit check catch an error?"

## ME5. Maximum bending moment occurs at the middle [H]
- **Why:** symmetric examples dominate early courses.
- **Correct:** it occurs where shear changes sign. For a point load off-center, it is at the load.
- **Diagnostic:** "Where is the maximum moment for a 12 kN load at 2 m on a 6 m beam?"
- **Exercise:** draw the shear and moment diagrams.
- **Follow-up:** "How does the maximum moment relate to the shear diagram?"

## ME6. Heat and temperature are the same, or work and heat are state properties [Lit]
- **Why:** everyday usage.
- **Correct:** heat and work are energy transfers across a boundary and depend on the process. Internal energy is a property.
- **Diagnostic:** "Is heat a property of a system?"
- **Exercise:** compare two paths between the same states.
- **Follow-up:** "Which quantities are path functions?"

## ME7. Bernoulli applies everywhere [H]
- **Why:** it is a handy equation.
- **Correct:** it assumes steady, incompressible, inviscid flow along a streamline with no shaft work or heat transfer. Real pipes need losses.
- **Diagnostic:** "List the assumptions of Bernoulli's equation and a case where they fail."
- **Exercise:** add a head loss term.
- **Follow-up:** "Which assumption fails in a long rough pipe?"

## ME8. A safety factor makes a design safe [H]
- **Why:** it sounds like a guarantee.
- **Correct:** a safety factor accounts for uncertainty in loads, material and model. It does not protect against a wrong model or the wrong failure mode.
- **Diagnostic:** "A beam has a factor of 3 on yield. Could it still fail? How?"
- **Exercise:** name failure modes (buckling, fatigue, connections).
- **Follow-up:** "What would you check beyond stress?"

## ME9. Longer columns just need more strength [H]
- **Why:** crushing is the first picture.
- **Correct:** slender columns fail by elastic instability at a load below the crushing load.
- **Diagnostic:** "Why does a long thin ruler bend sideways when compressed?"
- **Exercise:** compute the Euler load for two lengths.
- **Follow-up:** "How does the effective length depend on the end supports?"

## ME10. Round numbers imply precision [H]
- **Why:** calculator outputs show many digits.
- **Correct:** report precision consistent with the inputs and the model.
- **Diagnostic:** "A load known to two digits gives 31.830988 MPa. How should you report it?"
- **Exercise:** round and explain.
- **Follow-up:** "Why is false precision a risk in design?"
