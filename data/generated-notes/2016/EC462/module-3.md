# Mixed Signal Circuit Design (EC462) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats the two-stage CMOS operational amplifier, its frequency compensation, and the biasing and reference circuits that make analog blocks supply- and temperature-independent.

## Two-stage CMOS op-amp
A typical topology uses a differential input stage (first stage, high gain, differential-to-single-ended conversion with a current-mirror load) followed by a common-source output stage (second stage, voltage swing). The low-frequency gain is

A_0 = A_1·A_2 = (g_m1·R_out1)(g_m2·R_out2)

Design trade-offs include gain, bandwidth, slew rate, output swing and power. The slew rate is limited by the tail current charging the compensation capacitor:

SR ≈ I_tail/C_C

A phase margin of at least 45°, and preferably about 60°, is required for stable closed-loop operation.

## Frequency compensation - Miller compensation
- A capacitor C_C connected between the first-stage output and the second-stage output is multiplied by the second-stage gain (Miller effect), splitting the poles apart: the dominant pole moves to a low frequency and the output pole moves higher.
- Gain-bandwidth product: GBW = g_m1/C_C.
- The compensation introduces a right-half-plane zero at z = g_m2/C_C, which degrades the phase margin; it is removed by a series nulling resistor R_Z ≈ 1/g_m2 or by cascode compensation.

**Exam tip:** Explain pole splitting and why the RHP zero is undesirable.

## Bandgap references
- **Supply-independent biasing:** a current source built from a diode-connected pair with a resistor (or a β-multiplier) whose current depends on geometry and resistance rather than V_DD while the devices stay in saturation.
- **Temperature-independent reference:** combine a PTAT voltage (proportional to absolute temperature, from ΔV_BE = (kT/q) ln n) with a CTAT voltage (V_BE falls with temperature):

V_REF = V_BE + K·ΔV_BE ≈ 1.2 V

The coefficient K is chosen so the temperature derivatives cancel. Common implementations are the Widlar and Brokaw cells and the op-amp-based bandgap.

## Quick self-check
1. What sets the slew rate of a two-stage op-amp? - The tail current divided by the compensation capacitor, I_tail/C_C.
2. What is pole splitting? - Miller multiplication moves the dominant pole down and the output pole up.
3. Why is the bandgap voltage about 1.2 V? - It is the bandgap of silicon extrapolated to 0 K.
