# Basics Of Electronics Engineering (EC100) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies diodes and transistors to practical circuits: rectifiers and DC power supplies (half-wave, full-wave, bridge, capacitor filter, Zener regulator), and amplifiers and oscillators (common-emitter amplifier, feedback, RC phase-shift oscillator), including the public address system as an application. It connects device theory to real circuits that convert and generate signals.

## Rectifiers and DC power supplies
A DC power supply converts AC mains into steady DC.

- Block diagram: transformer (step down) → rectifier → filter → regulator → load.
- Half-wave rectifier: one diode conducts during half the cycle. `Vdc = Vm/π`, ripple frequency = supply frequency (50 Hz), poor efficiency.
- Full-wave centre-tap: two diodes, both half-cycles used. `Vdc = 2Vm/π`, ripple frequency = 100 Hz.
- Bridge rectifier: four diodes, no centre-tap needed; same `Vdc = 2Vm/π`, PIV is half of the centre-tap version.
- Capacitor filter: shunts ripple while charging on peaks; ripple factor decreases with larger C and heavier load resistance.
- Zener voltage regulator: Zener in reverse across the load with a series resistor; holds `VL ≈ VZ` despite input/load variations.

**Exam tip:** Draw the bridge circuit and waveforms, and compare the three rectifiers on efficiency, ripple frequency and PIV - a high-yield question.

## Common-emitter amplifier
The CE amplifier is the most common BJT amplifier stage.

- Biasing: resistors set the operating point Q in the active region (base divider bias is common).
- Coupling capacitors block DC, pass AC at input and output.
- Gains: `Av = -β(RC/rin)` approximately - the negative sign indicates 180° phase inversion.
- It provides medium input resistance, high output resistance, and both current and voltage gain.
- Distortion arises if the signal drives the transistor into cutoff or saturation.

**Exam tip:** Explain the function of each component (coupling capacitors, emitter bypass capacitor, bias network) - examiners usually want that, not just the formula.

## Feedback and oscillators
Feedback returns part of the output to the input; oscillators use feedback to generate signals.

- Negative feedback: reduces gain but improves bandwidth, stability, distortion and input/output impedance.
- Positive feedback: reinforces input - used for oscillators.
- Barkhausen criterion: for sustained oscillation, loop gain `Aβ = 1` and total phase shift = 0° (or 360°).
- Oscillator types: RC phase shift, Wien bridge, Hartley, Colpitts, crystal.
- RC phase-shift oscillator: an amplifier with 180° shift plus a three-section RC network providing another 180° - a feedback network of R and C gives frequency `f = 1/(2πRC√6)`.

**Exam tip:** State the Barkhausen criterion and derive the RC oscillator frequency - a classic 5-mark item.

## Public Address (PA) system
A block-diagram application of amplifiers.

- Chain: microphone (transducer) → pre-amplifier → mixer → tone control → power amplifier → loudspeaker.
- The pre-amplifier raises the small microphone signal; the power amplifier drives the speaker with current and voltage.
- Impedance matching between power amplifier and speakers ensures maximum power transfer.
- Used in auditoriums, announcements and stage sound.

**Exam tip:** Draw the block diagram and label each block's function - a simple, reliable marks-scoring answer.

## Quick self-check
1. What is the ripple frequency of a full-wave rectifier on a 50 Hz supply? - 100 Hz.
2. State the Barkhausen criterion. - Loop gain magnitude 1 and total phase shift 0° (360°).
3. What does a Zener regulator keep constant? - The load voltage (approximately VZ) despite variations in input voltage or load.
