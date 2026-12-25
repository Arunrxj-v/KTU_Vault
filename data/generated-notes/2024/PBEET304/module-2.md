# ANALOG ELECTRONICS (PBEET304) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 2 extends transistor amplifiers to field-effect devices (JFET and MOSFET), studies the frequency response of BJT and FET amplifiers, and develops feedback theory and oscillator circuits including RC, tuned and crystal oscillators.

## Introduction to JFET
- Reverse-biased gate junction; VGS controls the channel width.
- Saturation: ID = IDSS(1 − VGS/VP)².
- Very high input impedance (leakage only); voltage-controlled.
- gm = (2IDSS/|VP|)(1 − VGS/VP).

## JFET biasing circuits
- Self-bias: VGS = −ID·RS (RG to ground).
- Fixed bias: VGG sets VGS directly.
- Voltage divider: VG = VDD·R2/(R1 + R2), VGS = VG − ID·RS.
- Solve the bias line with Shockley's equation.

**Exam tip:** Substitution gives a quadratic in ID; pick the root in the saturation region.

## Common source amplifier
- Gate input, drain output, source grounded (or RS bypassed).
- Av = −gm(RD ∥ rd ∥ RL), Zi = RG, Zo = RD ∥ rd.
- Like a CE stage but with far higher input impedance.

## MOSFET construction
- Gate insulated by SiO2 over the channel: extremely high input resistance.
- The channel between source and drain is controlled by the gate voltage.
- D-types have a built-in channel; E-types do not.

## D-MOSFET, E-MOSFET and complementary MOSFET
- D-MOSFET: depletion (VGS < 0) and enhancement (VGS > 0) modes; ID = IDSS(1 − VGS/VP)².
- E-MOSFET: conducts above threshold, ID = k(VGS − VT)².
- CMOS pairs n- and p-channel devices: low static power (digital ICs, analog switches).

## Amplifier frequency response - basic concepts
- Flat midband gain, falling at low frequency (capacitors) and high frequency (device capacitances).
- −3 dB points give BW = fH − fL.
- Gain-bandwidth product is roughly constant.

## BJT amplifier frequency response
- Low-frequency breakpoints: Cin, Cout, CE (short-circuit time constants).
- High-frequency roll-off: Cπ, Cμ, with Miller multiplication of Cμ.
- ft = gm/(2π(Cπ + Cμ)).

## FET amplifier frequency response
- Similar shape; Cgs, Cgd (Miller) and Cds dominate at high frequency.
- Very high input impedance at low frequency, falling as Cgs takes effect.

## Feedback concepts
- Negative feedback: Af = A/(1 + Aβ) - lower gain, but stable, wider bandwidth, less distortion, changed impedances.
- Aβ is the loop gain.
- Positive feedback with Aβ = 1 and 0° (360°) total phase shift oscillates - the Barkhausen criterion.

## Feedback connection types
- Four topologies: voltage-series, voltage-shunt, current-series, current-shunt.
- Voltage sampling lowers output impedance; current sampling raises it.
- Series input raises input impedance; shunt input lowers it.

## Practical feedback circuits
- Unbypassed RE - current-series.
- Collector-to-base resistor - voltage-shunt.
- Op-amp feedback: inverting (voltage-shunt), non-inverting (voltage-series).

## Oscillators - phase shift oscillator
- Three RC sections give 180°; the CE amplifier adds 180° → 360°.
- f = 1/(2πRC√6) and gain ≥ 29.

**Exam tip:** Zero the imaginary part of the loop gain to derive f; the real part gives the minimum gain.

## Wien bridge oscillator
- Lead-lag network gives 0° at f = 1/(2πRC); gain must be 3 (1 + Rf/R1 = 3).
- Low distortion, good stability - used in audio generators.

## Tuned oscillator circuits
- LC tank sets f = 1/(2π√(LC)).
- Colpitts: capacitive divider; Hartley: inductive divider.

## Crystal oscillator
- Quartz crystal: very high-Q resonance with closely spaced series and parallel frequencies.
- Oscillation locks to the crystal frequency - extremely stable.
- Used in clocks and radios.

## Quick self-check
1. Why is the JFET input impedance very high? - The gate junction is reverse biased, so only leakage current flows.
2. State the Barkhausen criterion. - Loop gain magnitude 1 with 0° (360°) total phase shift.
3. Why does negative feedback widen bandwidth? - Gain drops by (1 + Aβ) while the gain-bandwidth product stays roughly constant.
