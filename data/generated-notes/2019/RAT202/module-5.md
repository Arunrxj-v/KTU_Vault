# Kinematics And Dynamics Of Mechanisms (RAT202) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces mechanical vibrations, a key dynamic behaviour of machines and mechanisms. It covers free, damped, and forced vibrations, and the standard measures used in engineering practice.

## Types of vibration
Vibration is an oscillatory motion about an equilibrium position.

- Free vibration: occurs without external excitation after an initial disturbance, at the natural frequency.
- Forced vibration: sustained by a periodic external force; the response frequency equals the excitation frequency, with amplitude depending on the frequency ratio.
- Damped vibration: amplitude decays because of energy dissipation.
- Other classifications: linear vs non-linear, longitudinal, transverse, or torsional, and deterministic vs random.

**Past KTU question:** Explain free, damped and forced vibrations; what are the different types of vibrations?

**Exam tip:** Resonance occurs when the excitation frequency approaches the natural frequency, so the amplitude peaks.

## Undamped free vibration
For a mass m on a spring of stiffness k:

- Equation: m ẍ + k x = 0.
- Natural frequency: ω_n = √(k/m) rad/s, f_n = ω_n / (2π) Hz.
- Period: T = 2π√(m/k).
- The response is x(t) = A cos(ω_n t) + B sin(ω_n t).

**Exam tip:** Example - m = 50 kg, k = 30 kN/m gives ω_n = √(30000/50) = 24.5 rad/s, f_n ≈ 3.9 Hz.

## Damped free vibration
With a viscous damper c: m ẍ + c ẋ + k x = 0.

- Damping ratio ζ = c / c_c with critical damping c_c = 2√(km).
- Under-damped (ζ < 1): oscillatory decay, damped frequency ω_d = ω_n √(1 - ζ²).
- Critically damped (ζ = 1): fastest return without oscillation.
- Over-damped (ζ > 1): slow, non-oscillatory return.
- Logarithmic decrement δ = ln(x1/x2) = 2πζ/√(1 - ζ²), so ζ can be found from two consecutive amplitudes.

**Past KTU question:** What is meant by under-damping, over-damping, and critical damping? A vibrating system consists of 50 kg mass, 30 kN/m stiffness and a damper with 20% of critical damping - determine ζ, ω_d, c_c, δ, and the ratio of two consecutive amplitudes.

**Exam tip:** For ζ = 0.2: c_c = 2√(50·30000) = 2449 N·s/m, ω_d = 24.5·0.98 = 24.0 rad/s, δ = 2π(0.2)/√0.96 ≈ 1.28, amplitude ratio ≈ e^1.28 ≈ 3.6.

## Forced vibration and resonance
For harmonic excitation F0 sin ωt: m ẍ + c ẋ + k x = F0 sin ωt.

- Steady-state amplitude X = (F0/k) / √[(1 - r²)² + (2ζr)²], where r = ω/ω_n.
- Magnification factor M = 1/√[(1 - r²)² + (2ζr)²].
- Phase lag tan φ = 2ζr / (1 - r²).
- At resonance r = 1, M = 1/(2ζ); with light damping the amplitude becomes very large.
- Vibration isolation uses r > √2 so that transmissibility is less than one.

**Exam tip:** Damping reduces the resonance peak but increases transmissibility at high frequency ratios - the design must trade these off.

## Vibration measurement and control
- Instruments: seismometer (low natural frequency), accelerometer (high natural frequency), and vibrometer.
- Control methods: balancing, isolation mounts, tuned absorbers, and active damping.
- Machine health monitoring uses the vibration spectrum to detect bearing faults and unbalance.

**Exam tip:** An accelerometer works when the seismic mass is effectively stationary, i.e. ω_n is well above the measured range.

## Quick self-check
1. Write the natural frequency of a spring-mass system. - ω_n = √(k/m).
2. What is the critical damping coefficient? - c_c = 2√(km).
3. What damping ratio gives the fastest non-oscillatory return? - ζ = 1 (critically damped).
