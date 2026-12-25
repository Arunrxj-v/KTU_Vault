# Analog Circuits (PCECT303) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops small-signal amplifier analysis: the hybrid-π model for BJTs and MOSFETs, the Miller effect that governs high-frequency response, and the way cascading stages trades gain against bandwidth. It ends with the cascode, a circuit that recovers bandwidth without sacrificing gain.

## BJT small-signal amplifiers
In the hybrid-π model gm = IC/VT, rπ = β/gm and ro = VA/IC. For a CE amplifier with bypassed emitter, the mid-band gain is Av = −gm(RC || ro || RL); input resistance is Rin = R1 || R2 || rπ and output resistance Rout = RC || ro. Coupling and bypass capacitors set the lower cut-off frequencies, while transistor and Miller capacitances set the upper cut-off; the mid-band is where gain is nearly constant.

Designing an RC-coupled CE stage means choosing the Q point, selecting RC for gain and swing, and sizing coupling capacitors so their reactances are small at the lowest signal frequency.

**Exam tip:** Compute the small-signal parameters from the DC operating point first; every gain formula depends on them.

## High-frequency model, Miller effect and fT
At high frequency the hybrid-π model adds Cπ between base and emitter and Cμ between base and collector. Because the collector sees a large voltage gain, Cμ is multiplied by (1 + |Av|) when referred to the base: the Miller capacitance. This creates the dominant pole and limits bandwidth. The common-emitter short-circuit current gain falls as β(f) = β0/[1 + j(f/fβ)]; fβ is the beta cut-off frequency and the unity-gain bandwidth is fT = β0fβ ≈ gm/[2π(Cπ + Cμ)]. Gain-bandwidth is therefore roughly fixed for a given device and bias.

**Exam tip:** fT is the frequency of unity current gain, not the voltage-gain bandwidth; keep the two distinct.

## MOSFET and multistage amplifiers
A common-source amplifier has Av = −gm(RD || ro || RL), Rin ≈ RG and Rout = RD || ro. With a current-source load, RD is replaced by the high output resistance of the source, giving high gain but high output impedance; with a diode-connected load the load resistance is 1/gm, giving low gain and a well-defined bias. Cascading stages multiplies the gains (adds the dB gains), raises overall input resistance if a high-Rin stage comes first, and lowers overall bandwidth because the poles combine and the dominant pole moves. A cascode (CE followed by CB) reduces the Miller effect on the input device, giving wider bandwidth, high gain, Rout ≈ ro2 and Rin ≈ rπ of the input device.

**Exam tip:** For multistage amplifiers, identify the dominant pole to estimate bandwidth; multiplying stage gains does not preserve single-stage bandwidth.

## Quick self-check
1. What is the Miller capacitance? Cμ multiplied by (1 + |Av|) as seen at the base.
2. What does fT represent? The frequency at which short-circuit current gain is unity.
3. Why does a cascode improve bandwidth? The input device has little voltage gain, so Miller multiplication is small.
