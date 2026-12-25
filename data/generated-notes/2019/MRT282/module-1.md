# FUNDAMENTALS OF ANALOG AND DIGITAL ELECTRONICS (MRT282) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 1 covers the analog foundation: the BJT common-emitter amplifier and feedback, JFET and MOSFET characteristics, oscillators, and the op-amp with its basic amplifier circuits.

## BJT as an amplifier (CE configuration)
A BJT is a current-controlled three-terminal device that amplifies a small input signal when biased in the active region.
- CE circuit: base is the input, collector the output, emitter common.
- i_c = β i_b; the output is 180° out of phase with the input.
- Voltage gain A_V = -h_fe (R_C ∥ R_L) / h_ie.

**Exam tip:** The 180° phase inversion of the CE amplifier is a standard short-answer question.

## Concept of feedback
Feedback returns a fraction of the output to the input.
- Negative feedback: A_f = A / (1 + βA); lower gain but wider bandwidth and less distortion.
- Positive feedback (βA ≥ 1) causes oscillation - the basis of oscillators.

## JFET and MOSFET: construction and characteristics
A JFET is a voltage-controlled device; a reverse-biased pn junction controls the channel current between source and drain.
- N-channel JFET: p-type gate over an n-type channel; V_GS sets the depletion width and hence I_D.
- I_D = I_DSS (1 - V_GS/V_P)²; the drain characteristic has ohmic, saturation and breakdown regions.
- MOSFET: insulated gate; the enhancement type has no channel at V_GS = 0 and turns on at V_GS > V_T, while the depletion type has a built-in channel.

**Exam tip:** Sketching the JFET drain characteristics and transfer curve is frequently asked.

## Comparison of BJT and FET
- BJT: bipolar, current-controlled; FET: unipolar, voltage-controlled.
- FET has higher input impedance, lower noise and better thermal stability; BJT is faster with higher transconductance.

## Oscillators: Barkhausen criterion and classification
An oscillator converts DC energy into a sustained sinusoid.
- Barkhausen criterion: |Aβ| = 1 and a loop phase shift of 0° (or 360°).
- Classification: RC (phase-shift, Wien), LC (Hartley, Colpitts) and crystal; the network sets the frequency.

**Exam tip:** State both the magnitude and phase conditions.

## RC phase-shift oscillator
- The amplifier gives 180° and three RC sections give another 180° (about 60° each).
- f = 1 / (2πRC√6) for identical sections.
- Simple, but poor stability; used at audio frequencies.

## Hartley oscillator
- LC oscillator with a tapped inductor (L1, L2) and capacitor C; the split inductor supplies feedback.
- f = 1 / (2π√((L1 + L2) C)); good stability, used at radio frequencies.

## Ideal characteristics of an op-amp
An op-amp is a high-gain differential amplifier. Ideally it has infinite open-loop gain, infinite input impedance, zero output impedance, infinite bandwidth and infinite CMRR.

## Offset voltage and offset current
Ideally the output is zero for zero input; real op-amps deviate.
- V_IO is the input DC voltage needed to make the output zero.
- I_IO = |I_B+ - I_B-|; both are compensated with offset-null pins or external resistors.

## Frequency response
- Practical op-amp gain rolls off at -20 dB/decade above the dominant pole.
- Gain-bandwidth product is constant (A × f); slew rate limits large signals.

## Inverting and non-inverting amplifier
- Inverting: gain = -Rf/R1, input impedance R1.
- Non-inverting: gain = 1 + Rf/R1, very high input impedance.
- Both use negative feedback for stable gain.

## Quick self-check
1. **Q:** Barkhausen condition? **A:** |Aβ| = 1 with 0° or 360° loop phase shift.
2. **Q:** Why does CE invert the signal? **A:** Rising base current lowers the collector voltage.
3. **Q:** Non-inverting gain? **A:** A_V = 1 + R_f/R_1.
