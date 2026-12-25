# CIRCUITS & NETWORKS (EET201) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module treats resonance in single-phase AC circuits and power analysis in three-phase circuits. It develops series and parallel resonance, bandwidth and quality factor, then complex power in balanced loads and the analysis of unbalanced star and delta networks, including Millman's theorem and neutral shift.

## Series resonance
A series RLC circuit is resonant when XL = XC, so the net reactance is zero and the impedance is purely resistive.
- Resonant frequency: f0 = 1/(2π√(LC)), or ω0 = 1/√(LC).
- At resonance Z = R (minimum), current is maximum, and the power factor is unity.
- Below f0 the circuit is capacitive; above f0 it is inductive.
- Quality factor Q = ω0L/R = 1/(ω0CR) = (1/R)√(L/C); the voltage across L or C at resonance is Q times the supply voltage (voltage magnification).
**Exam tip:** Q also equals f0/bandwidth, which links all the standard formulas.

## Bandwidth and parallel resonance
Bandwidth BW = f2 - f1 is the interval between half-power frequencies, where current falls to 1/√2 of its maximum; BW = f0/Q.
- High Q means sharp selectivity (narrow bandwidth); low Q means a broad response.
- The parallel resonance studied here is a series RL branch in parallel with C; at resonance the total current is in phase with the supply voltage and the impedance is high.
- For this practical circuit ω0 = √(1/(LC) - (R/L)²), which reduces to 1/√(LC) when R is small.
**Exam tip:** Do not use 1/√(LC) blindly for the practical parallel circuit - include the R/L term when R is not negligible.

## Power in three-phase circuits
For a balanced load the total complex power is S = 3 Vph Iph* = √3 VL IL∠φ.
- Active power P = √3 VL IL cos φ; reactive power Q = √3 VL IL sin φ; apparent power |S| = √3 VL IL.
- In star VL = √3 Vph and IL = Iph; in delta Vph = VL and IL = √3 Iph.
- Two wattmeter readings give P = W1 + W2 and Q = √3(W1 - W2) for a balanced load.
**Exam tip:** The √3 VL IL formula is valid for both star and delta balanced loads.

## Unbalanced three-wire delta circuit
In a three-wire delta load the phase voltages are fixed by the balanced supply, but phase currents differ because the impedances differ.
- Phase currents: Iab = Vab/Zab, Ibc = Vbc/Zbc, Ica = Vca/Zca.
- Line currents by KCL: Ia = Iab - Ica, Ib = Ibc - Iab, Ic = Ica - Ibc; their phasor sum is zero.
- Total power is the sum of phase powers: P = Pab + Pbc + Pca.
**Exam tip:** Take one phase voltage as reference and keep the ±120° phasor order consistent - sign slips are the commonest error.

## Unbalanced star circuit, Millman's theorem and neutral shift
With an unbalanced star load the load neutral no longer sits at the supply neutral potential, so the phase voltages across the load become unequal - this is **neutral shift**.
- Millman's theorem gives the neutral displacement voltage: VN'N = (Σ Vi Yi)/(Σ Yi), where Vi are the phase voltages and Yi = 1/Zi.
- Load phase voltages are then V1' = V1 - VN'N, and each phase current follows from Ohm's law.
- In a four-wire star circuit the neutral conductor fixes the load neutral, so no shift occurs, but it carries the unbalanced current IN = Ia + Ib + Ic.
**Exam tip:** Millman's theorem is the expected method for both four-wire and three-wire unbalanced star loads.

## Quick self-check
1. What is the impedance of a series resonant circuit? - Purely resistive, Z = R.
2. What is the bandwidth when f0 = 1 kHz and Q = 50? - BW = f0/Q = 20 Hz.
3. Does neutral shift occur in a four-wire star load? - No; the neutral conductor holds the load neutral at source-neutral potential.
