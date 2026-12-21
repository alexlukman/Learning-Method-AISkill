# Electrical Engineering: Misconception Library

Labels: **[Lit]** pattern reported in the circuits education literature (documented in work on DC circuits, for example McDermott and Shaffer and the DIRECT diagnostic; specific entries not individually re-verified here); **[H]** practitioner-reported hypothesis. Use the diagnostic to test whether this student holds it.

## E1. Current is used up as it flows [Lit]
- **Why:** bulbs "consume" electricity.
- **Correct:** in a series loop the current is the same everywhere. Energy per charge is transferred in components.
- **Diagnostic:** "Two bulbs in series. Compare the current before and after the first bulb."
- **Exercise:** compute 12 V across 4 and 2 ohms: 2 A in both.
- **Follow-up:** "What differs across the two resistors?" (voltage)

## E2. A battery supplies a fixed current [Lit]
- **Why:** "the battery pushes current".
- **Correct:** an ideal source fixes voltage. Current depends on the load.
- **Diagnostic:** "Add a resistor in series. What happens to the current?"
- **Exercise:** compute before and after.
- **Follow-up:** "What if it is added in parallel?"

## E3. Local reasoning: a change affects only the nearby component [Lit]
- **Why:** circuits are read piece by piece.
- **Correct:** changes propagate through the whole network because of conservation laws.
- **Diagnostic:** "If you increase one resistor in a series circuit, what happens to the voltage across the other?"
- **Exercise:** compute both cases.
- **Follow-up:** "What if the resistors were in parallel with the source?"

## E4. Parallel resistors increase resistance [Lit/H]
- **Why:** more components feel like more resistance.
- **Correct:** parallel paths give more routes, so the equivalent resistance is smaller than the smallest branch.
- **Diagnostic:** "What is the equivalent of 6 and 3 ohms in parallel? Is it larger than 3?"
- **Exercise:** compute (2 ohm) and explain.
- **Follow-up:** "What happens to the total current drawn?"

## E5. Voltage is a property at a point, or a short circuit has high voltage [Lit]
- **Why:** voltage is confused with charge or current.
- **Correct:** voltage is a potential difference between two points. Across an ideal short it is zero, and the current is limited by the rest of the circuit.
- **Diagnostic:** "What is the voltage across a wire connecting two points? Across an open switch?"
- **Exercise:** analyze a circuit with a shorted resistor.
- **Follow-up:** "Where does the source voltage appear?"

## E6. The Thevenin resistance is found with sources left in [H]
- **Why:** the procedure is memorized.
- **Correct:** turn off independent sources (voltage sources become shorts, current sources become opens) when finding Rth.
- **Diagnostic:** "For 12 V, 6 ohm series, 3 ohm to ground: what is Rth and why?"
- **Exercise:** compute 6 parallel 3 = 2 ohm.
- **Follow-up:** "What if the source had internal resistance?"

## E7. An RC circuit charges linearly [H]
- **Why:** early slope looks straight.
- **Correct:** charging is exponential, with time constant tau = R C. After tau the capacitor is at about 63% of its final value.
- **Diagnostic:** "How long to reach full charge, and what is the voltage after one time constant?"
- **Exercise:** compute 5 V, tau = 1 s: 3.16 V at tau, 4.75 V at 3 tau.
- **Follow-up:** "Does it ever reach exactly 5 V?" (mathematically no)

## E8. An ideal op-amp input draws current, or its output is determined by the input alone [H]
- **Why:** weak model of feedback.
- **Correct:** ideal op-amp inputs draw no current. With negative feedback the inputs are driven to the same voltage (virtual short).
- **Diagnostic:** "In an inverting amplifier, what is the voltage at the inverting input and why?"
- **Exercise:** derive gain = -Rf / Rin.
- **Follow-up:** "What if feedback were positive?"

## E9. Reference directions have a physical meaning [H]
- **Why:** treated as the actual direction of flow.
- **Correct:** reference directions are bookkeeping choices. A negative result means the actual direction is opposite.
- **Diagnostic:** "If you assume current in the wrong direction, what happens?"
- **Exercise:** solve with both choices and compare.
- **Follow-up:** "Does power balance depend on the choice?"

## E10. Safe-looking low voltage means safe in any case [H]
- **Why:** voltage is the only number people hear.
- **Correct:** danger depends on current, energy and the path. Batteries can supply large currents and heat wires. Mains voltage can kill.
- **Diagnostic:** "Why can a car battery cause burns at 12 V?"
- **Exercise:** estimate the current into a short with a small resistance.
- **Follow-up:** "Name a protection device and what it does."
