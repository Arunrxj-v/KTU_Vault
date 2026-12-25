# Basic Electrical & Electronics Engineering (GZEST204) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module builds the electrical foundations of the course: how alternating voltages are generated and described, DC circuit laws, the behaviour of R, L and C under AC, three-phase systems, and AC power.
## Generation of alternating voltages
Faraday's law says an induced emf equals the rate of change of flux linkage: e = −N dΦ/dt.
- Rotating a coil in a magnetic field produces a sinusoidal emf, the elementary generator.
- Sinusoid: v = V_m sin ωt, where ω = 2πf and period T = 1/f.
- For a sine wave: average value over a half cycle = 2V_m/π, RMS = V_m/√2, form factor = RMS/average = 1.11.
## DC circuits
Ohm's law V = IR holds for resistive elements; Kirchhoff's current law (KCL) states ΣI at a node = 0 and Kirchhoff's voltage law (KVL) states ΣV around a loop = 0.
- Resistances in series add; in parallel 1/R_eq = Σ1/R.
- Voltage divider: V_x = V · R_x / R_total (series).
- Current divider: I_x = I · R_other / (R_x + R_other) for two parallel resistors.
**Exam tip:** redraw the circuit and mark reference directions before applying KCL/KVL.
## AC circuits
- Pure resistor: v and i in phase, opposition R.
- Pure inductor: current lags voltage by 90°, inductive reactance X_L = ωL = 2πfL.
- Pure capacitor: current leads voltage by 90°, capacitive reactance X_C = 1/(ωC).
- Impedance Z = R + j(X_L − X_C), with |Z| = √(R² + X²) and phase angle θ = tan⁻¹(X/R).
## Three-phase AC systems
Three voltages of equal magnitude, 120° apart: v_a = V_m sin ωt, v_b = V_m sin(ωt − 120°), v_c = V_m sin(ωt + 120°).
- Star (Y) connection: V_L = √3 V_ph, I_L = I_ph.
- Delta (Δ) connection: V_L = V_ph, I_L = √3 I_ph.
- For a balanced load, total power is constant and equals 3 V_ph I_ph cos φ = √3 V_L I_L cos φ.
## Power in AC circuits
For single phase: P = VI cos φ (active, watts), Q = VI sin φ (reactive, VAR), S = VI (apparent, VA), with S² = P² + Q².
- Power factor cos φ is the ratio P/S; a low power factor increases current for the same power.
- In a balanced three-phase system, P = √3 V_L I_L cos φ.
## Quick self-check
1. RMS value of a 100 V peak sine wave? 70.7 V.
2. In a star-connected balanced system with 400 V line voltage, what is the phase voltage? 231 V.
3. What does a power factor of 0.8 mean? Active power is 80% of apparent power.
