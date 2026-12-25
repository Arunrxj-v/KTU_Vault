# Analog And Digital Electronics (MRT203) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Feedback is the single most important idea in analog amplifier design: returning part of the output to the input changes gain, bandwidth, distortion and impedance in predictable ways. This module defines the four feedback topologies and derives their properties.

## Feedback and its types
**Feedback** is the process of returning a fraction of the output signal to the input of an amplifier.

**Past KTU question:** Explain the concept of feedback and its types. Mention the advantages of negative feedback.

- **Positive (regenerative) feedback:** the returned signal adds to the input, increasing gain; used in oscillators and Schmidt triggers, but may drive the amplifier into saturation.
- **Negative (degenerative) feedback:** the returned signal subtracts from the input, reducing gain but stabilising it; the basis of almost every practical amplifier.
- The four topologies depend on what is sampled at the output and how it is mixed at the input: **voltage-series, voltage-shunt, current-series, current-shunt**.
- The feedback factor β is the fraction of output returned; the loop gain is **Aβ**, and the closed-loop gain is **Af = A / (1 + Aβ)**. For negative feedback the denominator is greater than one; if **Aβ ≫ 1**, **Af ≈ 1/β** - the gain depends only on the feedback network.

## Advantages of negative feedback
- **Gain stability:** relative change in gain is reduced by the factor (1 + Aβ).
- **Bandwidth extension:** BW_f = BW × (1 + Aβ) - gain falls but the product (gain-bandwidth) is roughly constant.
- **Reduced distortion and noise:** the loop corrects errors introduced inside the amplifier (by a factor 1 + Aβ).
- **Controlled input and output impedance** (see below).
- Cost: lower gain, and possible **instability** if the loop phase shift reaches 180° while Aβ ≥ 1 - addressed by compensation.

## Voltage-series and voltage-shunt topologies
**Past KTU question:** Explain the concept of negative feedback in amplifiers. Using this concept, explain voltage-series and voltage-shunt feedback topologies in detail with diagrams and equations.

- **Voltage-series feedback:** the output voltage is sampled and the feedback voltage is mixed in series with the input.
  - Avf = Av / (1 + Avβ)
  - Input impedance is increased: Rif = Ri(1 + Avβ)
  - Output impedance is reduced: Rof = Ro / (1 + Avβ)
  - Example: emitter follower / common-collector stage (voltage-series).
- **Voltage-shunt feedback:** the output voltage is sampled and the feedback current is mixed in shunt (parallel) with the input.
  - Transresistance gain: Rmf = Rm / (1 + Gmβ) (in terms of the appropriate gain and feedback factor)
  - Input impedance is reduced: Rif = Ri / (1 + Aβ)
  - Output impedance is reduced: Rof = Ro / (1 + Aβ)
  - Example: inverting op-amp configuration.
- In general: **series mixing raises input impedance, shunt mixing lowers it; voltage sampling lowers output impedance, current sampling raises it.**

**Exam tip:** Draw the two-port block diagram (source, amplifier, feedback network, load), label the input/output variables, then quote the impedance formulas - examiners expect the table of four topologies.

## Quick self-check
1. **What is loop gain?** - The product Aβ: gain around the feedback loop.
2. **Why does negative feedback widen bandwidth?** - The gain falls by (1 + Aβ), so the gain-bandwidth product stays roughly constant and the -3 dB bandwidth increases by the same factor.
3. **Which topology increases input impedance?** - Series mixing (voltage-series or current-series).
