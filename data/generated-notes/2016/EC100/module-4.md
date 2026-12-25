# Basics Of Electronics Engineering (EC100) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers analogue integrated circuits centered on the operational amplifier (block diagram, ideal op-amp, inverting and non-inverting configurations), digital ICs and logic gates, and electronic instrumentation - digital multimeter, digital storage oscilloscope and function generator. It bridges analogue building blocks, digital basics, and the measurement tools used in the lab.

## Operational amplifier
An op-amp is a high-gain differential amplifier IC (e.g. the μA741).

- Functional blocks: differential input stage → high-gain intermediate stage → level shifter → output stage (push-pull).
- Terminals: inverting (-), non-inverting (+), output, and power supplies.
- Ideal op-amp properties: infinite open-loop gain, infinite input impedance, zero output impedance, infinite bandwidth, zero offset.
- Practical golden rules (with negative feedback): input terminals draw no current, and `V+ = V-` (virtual short).
- Slew rate, CMRR and input offset voltage describe real limitations.

**Exam tip:** List the ideal characteristics in a table and use the two golden rules to analyse any feedback circuit - the fastest way to solve op-amp problems.

## Inverting and non-inverting amplifiers
The two basic op-amp configurations.

- Inverting amplifier: input to `-` through R1, feedback Rf, `+` grounded. Gain `Av = -Rf/R1` (negative = 180° phase shift); input impedance ≈ R1.
- Non-inverting amplifier: input to `+`, feedback network from output to `-`. Gain `Av = 1 + Rf/R1` (positive, in phase); very high input impedance.
- Voltage follower (buffer): non-inverting with `Rf = 0`, `R1 = ∞` - gain 1, used for impedance matching.
- Both rely on negative feedback, so the gain depends only on external resistors, not on the op-amp's internal gain.

**Exam tip:** Derive both gain formulas using the virtual-short rule - derivations are often worth more than the final answer.

## Digital ICs and logic gates
Digital circuits process two-level (0/1) signals.

- Basic gates: AND (`Y = A·B`), OR (`Y = A + B`), NOT (`Y = A'`).
- Derived gates: NAND, NOR, XOR (`Y = A⊕B`), XNOR - NAND and NOR are universal gates (any circuit can be built from them).
- Truth table for a 2-input NAND: 00→1, 01→1, 10→1, 11→0.
- IC families: TTL vs CMOS - speed, power, voltage levels.
- Boolean algebra (De Morgan's theorems: `(A·B)' = A' + B'`) simplifies gate networks.

**Exam tip:** Practice realizing a given expression with only NAND gates, and be able to write the truth table of any 2-input gate instantly.

## Electronic instrumentation
Instruments measure and display electronic quantities.

- Digital multimeter (DMM): measures voltage, current, resistance (and continuity); block diagram - input selector → ADC → display with range switching. Advantage: digital readout, high input impedance.
- Digital storage oscilloscope (DSO): captures and stores waveforms in memory; block diagram - attenuator → ADC → memory → display; features like trigger, cursor measurement and waveform freeze.
- Function generator: produces sine, square and triangular waves with adjustable frequency and amplitude; built from an oscillator plus shaping circuits.

**Exam tip:** Draw simple block diagrams for the DMM and DSO - commonly asked with 3-5 marks each.

## Quick self-check
1. What is the gain of an inverting amplifier with Rf = 10 kΩ and R1 = 1 kΩ? - -10.
2. Why are NAND gates called universal? - Any logic function can be implemented using only NAND gates.
3. What is the main advantage of a DSO over an analogue oscilloscope? - It stores the waveform digitally, allowing freeze, cursors and analysis of transient events.
