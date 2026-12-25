# Electrical Technology (EE209) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module deals with AC circuits at resonance and with the measurement of power in three-phase systems. Resonance explains how RLC circuits select frequencies, while the two-wattmeter method shows how total three-phase power is obtained from two readings.

## Series resonance

In a series RLC circuit the impedance is Z = R + j(ωL - 1/ωC). Resonance occurs when the reactances cancel, i.e. ωL = 1/ωC.

- Resonant frequency: f_r = 1/(2π√(LC)).
- At resonance Z = R (minimum), current is maximum and limited only by R.
- The voltage across L and C can be much larger than the supply voltage - this is voltage magnification.

**Past KTU question:** Derive expression for resonant frequency of the series RLC circuit; define the term series resonance.

**Exam tip:** Start from X_L = X_C, substitute ω = 2πf and solve for f - this derivation earns marks for the condition as well as the result.

## Q factor and bandwidth

The quality factor measures sharpness of resonance: Q = (1/R)√(L/C) = ω_r L / R = ω_r / (Δω).

- Bandwidth Δf = f_r / Q, the range between the half-power (-3 dB) frequencies.
- At half power, current is I_max/√2 and the power is half the resonant value.
- High Q means a narrow, sharply selective response; low Q means a broad response.

**Past KTU question:** Define the terms Q factor and bandwidth with necessary equations.

## Parallel resonance and comparison with series resonance

In a parallel (tank) circuit the L and C branches are connected across the supply. At resonance the circulating current between L and C can be large while the supply current is minimum.

- Impedance at resonance is maximum (ideally infinite in a lossless tank), so supply current is minimum.
- Series resonance is a voltage-magnification condition; parallel resonance is a current-magnification condition.
- The dynamic resistance of a practical tank at resonance is approximately R_d = L/(CR).

**Past KTU question:** Compare series and parallel resonance.

## Power measurement with two wattmeters

Two wattmeters are connected with their current coils in two lines and their voltage coils between those lines and the third line. For a balanced load:

- W_1 + W_2 = total real power P.
- W_1 - W_2 gives reactive information: tan φ = √3 (W_1 - W_2)/(W_1 + W_2).
- Power factor = cos φ, where φ is the load angle.

If one wattmeter reads zero, the power factor is 0.5; if it reads negative, the load is below 0.5 pf (the wattmeter connection must be reversed).

**Past KTU question:** With the help of a phasor diagram explain three-phase power measurement using two wattmeters.

**Exam tip:** Learn the tan φ formula - it converts two readings into power factor in one line.

## Quick self-check

1. At series resonance, what is Z? - Pure resistance R.
2. What does a Q of 50 mean for bandwidth if f_r = 1 kHz? - Δf = 20 Hz.
3. In a two-wattmeter test W_1 = W_2. What is the power factor? - cos φ = 1 (unity).
