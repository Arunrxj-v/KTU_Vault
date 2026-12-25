# Circuits & Networks (PCEET302) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers frequency-selective circuits and three-phase power. It develops series and parallel resonance with bandwidth and quality factor, then analyses balanced and unbalanced three-phase loads using complex power and Millman's theorem.

## Series resonance
For a series RLC circuit Z = R + j(ωL − 1/(ωC)). Resonance occurs at ω0 = 1/√(LC), where the reactance cancels, Z = R and the current is maximum. Below resonance the circuit is capacitive; above it, inductive. The quality factor is Q = ω0L/R = 1/(ω0RC) = (1/R)√(L/C). Current is 0.707 of maximum at the half-power frequencies, so bandwidth BW = ω2 − ω1 = ω0/Q = R/L rad/s, or f0/Q in hertz. At resonance the inductor and capacitor voltages are equal and opposite and can be Q times the source voltage, the phenomenon of voltage magnification.

**Exam tip:** The half-power frequencies satisfy ω1ω2 = ω0²; use this to find bandwidth without solving a quadratic.

## Parallel resonance
For a practical tank of R and L in series, in parallel with C, the admittance is Y = jωC + 1/(R + jωL). Setting Im(Y) = 0 gives ω0 = √(1/(LC) − R²/L²) = (1/√(LC))√(1 − R²C/L). When R is small this reduces to 1/√(LC). At resonance the impedance is maximum and nearly resistive, with dynamic resistance ≈ L/(CR), and the source current is minimum. The coil quality factor is Q = ω0L/R, and the tank circulates a current Q times the supply current.

**Exam tip:** Distinguish the exact resonant frequency from the ideal 1/√(LC); the R²/L² term matters for low-Q coils.

## Power in three-phase circuits
For a balanced load, phase voltage Vp and phase current Ip give per-phase complex power Sp = Vp Ip* = P + jQ. Total P = √3 VL IL cosφ, Q = √3 VL IL sinφ and |S| = √3 VL IL. In star VL = √3 Vp and IL = Ip; in delta VL = Vp and IL = √3 Ip. For an unbalanced three-wire delta load the line voltages are known from a balanced supply, so each phase current is Vphase/Zphase and the line currents follow from KCL. Total power is the sum of the three phase powers.

**Exam tip:** Use line quantities with √3 in the balanced formula; do not mix phase and line values.

## Unbalanced star circuits and neutral shift
In a four-wire star load the neutral holds the star point at source potential, so each phase voltage is fixed and phase currents are Vp/Zp, with the neutral current the phasor sum. In a three-wire star load there is no neutral, so the load star point floats. Millman's theorem gives VN'N = (Σ Vn Yn)/(Σ Yn), where Vn are source phase voltages and Yn load admittances. Each phase voltage is then Vn − VN'N; the displacement of the neutral point is called neutral shift and can cause serious overvoltage on one phase when the load is unbalanced.

**Exam tip:** Millman's theorem is the standard route; draw the shifted neutral on the phasor diagram to check the result.

## Quick self-check
1. What is the resonant frequency of a series RLC circuit? f0 = 1/(2π√(LC)).
2. How is Q defined in a series resonant circuit? Q = ω0L/R = 1/(ω0RC).
3. What causes neutral shift? An unbalanced three-wire star load without a neutral return, which displaces the load star point.
