# Ee 100 Basics Of Electrical Engineering (EE100) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats alternating current: how sinusoidal voltages are generated and characterized (frequency, period, average, RMS, form factor), phasor representation, analysis of simple AC circuits with impedance and power, and three-phase systems including star/delta connections and the two-wattmeter method. AC is the backbone of power engineering, so these ideas recur throughout the course.

## AC fundamentals
An alternating quantity changes magnitude and direction periodically.

- Generation: a coil rotating in a magnetic field produces `v = Vm sin ωt`, with ω = 2πf rad/s.
- Waveform terms: amplitude Vm, frequency f (Hz), period `T = 1/f`, angular frequency ω.
- Average value over half cycle: `Vavg = 2Vm/π ≈ 0.637 Vm`.
- RMS (effective) value: `Vrms = Vm/√2 ≈ 0.707 Vm` - it is the equivalent DC producing the same heating.
- Form factor: `RMS/Average = (Vm/√2)/(2Vm/π) = π/(2√2) ≈ 1.11`.
- Peak factor: `Vm/Vrms = √2 ≈ 1.414`.

**Exam tip:** Derive RMS for a sinusoid and remember 0.707 and 0.637 - numeric problems usually hinge on them.

## AC circuits: phasors, impedance, power
Phasors represent sinusoids as rotating vectors with magnitude and phase.

- Rectangular form `a + jb`, polar form `r∠θ`, with `r = √(a²+b²)`, `θ = tan⁻¹(b/a)`.
- Impedance: `Z = R + jX` (Ω), where `XL = 2πfL` and `Xc = 1/(2πfC)`; `V = IZ`.
- Series RL: `Z = R + jXL`, `|Z| = √(R²+XL²)`, current lags voltage by `θ = tan⁻¹(XL/R)`.
- Series RC: current leads voltage; series RLC: at resonance `XL = Xc`, `Z = R` (minimum), `f_r = 1/(2π√(LC))`.
- Power: instantaneous `p = vi`; real power `P = VI cos φ` (W); reactive power `Q = VI sin φ` (VAR); apparent power `S = VI` (VA); power factor `cos φ = P/S`.

**Exam tip:** Draw the impedance triangle and power triangle - they summarize phase relationships and make power-factor questions straightforward.

## Three-phase systems
Three sinusoids of equal magnitude, 120° apart, deliver power more efficiently than single phase.

- Generation: three coils 120° apart in space produce phase voltages `Va`, `Vb`, `Vc`.
- Advantages: constant instantaneous power, smaller conductors, two voltages available (star gives both line and phase).
- Star (Y) connection: line voltage `VL = √3 Vph`, line current `IL = Iph`; neutral available.
- Delta (Δ) connection: `VL = Vph`, `IL = √3 Iph`.
- Balanced three-phase power: `P = √3 VL IL cos φ`.
- Two-wattmeter method: `W1 + W2 = total power`; `tan φ = √3 (W1 - W2)/(W1 + W2)`; at unity power factor W1 = W2.

**Exam tip:** Remember both √3 relations and the two-wattmeter formula - derivations are not required, but the ratio formula is commonly needed for numericals.

## Quick self-check
1. RMS value of `230∠0°` V peak? - 230 V RMS means Vm ≈ 325 V; conversely Vrms = Vm/√2.
2. What is the power factor of a purely resistive circuit? - 1 (cos 0°).
3. In star connection, if Vph = 230 V, what is VL? - `√3 × 230 ≈ 398 V` (≈ 400 V).
