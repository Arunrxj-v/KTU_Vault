# Basic Electrical & Electronics Engineering (GZEST204) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces electronic components and devices: passive components and their coding, the PN junction diode, the BJT, digital logic, rectifier power supplies and amplifier basics.
## Electronic components
- Passive components (resistors, capacitors, inductors) need no external energy source; active components (diodes, transistors, op-amps) can control or amplify signals.
- Resistor specifications: resistance, tolerance, power rating. Capacitors: capacitance, voltage rating, type (ceramic, electrolytic). Inductors: inductance, current rating.
- Colour code for a 4-band resistor: first two bands digits, third multiplier, fourth tolerance (gold ±5%, silver ±10%). Example: brown-black-red-gold = 10 × 10² = 1 kΩ ±5%.
## PN junction diode
A PN junction formed from p-type and n-type material has a depletion region and a barrier potential (about 0.7 V for silicon).
- Forward bias: current flows readily beyond the knee voltage.
- Reverse bias: only a small leakage current until breakdown.
- V-I characteristic shows exponential forward conduction and a nearly flat reverse region.
**Exam tip:** sketch the V-I curve with labelled knee and breakdown voltages.
## Bipolar junction transistor
A BJT has three regions (emitter, base, collector) forming two junctions, in NPN or PNP structure.
- The base-emitter junction is forward biased and the base-collector reverse biased for active operation.
- A small base current controls a larger collector current: I_C = β I_B, and I_E = I_B + I_C.
## Digital electronics
- Binary number system uses base 2 (example: 1011₂ = 11₁₀).
- Boolean algebra manipulates logic variables with AND, OR, NOT (identities such as A + A′ = 1).
- Logic gates implement these operations; NAND and NOR are universal gates because any gate can be built from them.
## Rectifiers and power supplies
A DC power supply: transformer → rectifier → filter → regulator → load.
- Full-wave bridge rectifier uses four diodes; both half-cycles conduct, giving higher ripple frequency (2f) and better efficiency than a half-wave rectifier.
- Capacitor filter smooths the pulsating DC by charging at peaks and discharging through the load.
- Zener diode in reverse breakdown holds a nearly constant voltage, giving simple shunt regulation.
## Amplifiers
- Transistor as amplifier: operating in the active region with proper biasing, a small input variation produces a larger output variation.
- Public address system block diagram: microphone → pre-amplifier → power amplifier → loudspeaker.
## Quick self-check
1. What is the average forward drop of a silicon diode? About 0.7 V.
2. Why are NAND gates universal? Any Boolean function can be built from NAND alone.
3. What is the order of blocks in a DC power supply? Transformer, rectifier, filter, regulator.
