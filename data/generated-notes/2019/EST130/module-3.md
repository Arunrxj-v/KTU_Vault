# Basics Of Electrical & Electronics Engineering (EST130) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module analyses single-phase AC circuits using phasors - resistive, inductive and capacitive elements, RL, RC and RLC series circuits, power and power factor - and introduces balanced three-phase systems with star and delta connections.

## Phasor Representation
Sinusoidal quantities of the same frequency can be represented as rotating phasors.

- Forms: trigonometric (Vm sin(ωt+φ)), rectangular (a + jb), polar (V ∠φ), and complex exponential.
- For a series circuit, take the current as reference phasor and add voltages as vectors.
- Impedance: Z = R + jX, with |Z| = √(R² + X²) and phase angle φ = tan⁻¹(X/R).

## Simple AC Circuits
- **Pure resistance:** V and I in phase; P = VI.
- **Pure inductance:** XL = ωL = 2πfL; current lags voltage by 90°; average power zero.
- **Pure capacitance:** XC = 1/(ωC); current leads voltage by 90°; average power zero.
- **RL series:** Z = R + jXL; I lags V by φ = tan⁻¹(XL/R); P = I²R.
- **RC series:** Z = R - jXC; I leads V.
- **RLC series:** Z = R + j(XL - XC). If XL > XC the circuit is inductive; if XC > XL capacitive; if XL = XC it is at resonance, with I maximum and power factor unity. Resonant frequency f₀ = 1/(2π√(LC)).

## Power in AC Circuits
- **Active (real) power:** P = V I cos φ, in watts - the useful power.
- **Reactive power:** Q = V I sin φ, in VAR - exchanged with inductance/capacitance.
- **Apparent power:** S = V I, in VA.
- Power triangle: S² = P² + Q²; power factor = cos φ = P/S.
- For two coils in series across a supply, use P and Q to find total impedance and then each element: e.g. from P = I²R_total and Q = I²X_total, with I = S/V.

**Exam tip:** always state whether power factor is lagging or leading; in mixed-coil problems compute total R and X from the given P and Q first.

## Three-Phase AC Systems
Three voltages of equal magnitude, 120° apart. Advantages: constant power, smaller conductors, more economical, self-starting motors.

- **Star connection:** line voltage VL = √3 Vph and line current IL = Iph; neutral available.
- **Delta connection:** VL = Vph and IL = √3 Iph.
- **Balanced load:** per-phase impedance Z = R + jX; phase current Iph = Vph/Z; power per phase = Vph Iph cos φ; total power P = √3 VL IL cos φ.
- For a 415 V, 50 Hz supply, phase voltage in star is 415/√3 ≈ 240 V; in delta the phase voltage is 415 V.

## Quick self-check
1. What is the impedance of an RLC series circuit? → Z = R + j(XL - XC).
2. Define power factor. → cos φ = active power/apparent power = R/Z.
3. In a balanced delta load, give the relation between line and phase current. → IL = √3 Iph.
