# Control Engineering - II (IC302) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Compensation improves a control system's transient response, steady-state error and stability margins. This module covers the PID controller and the lead, lag and lag-lead compensators, with design steps in the frequency domain.

## PID controller

u(t) = K_p e(t) + K_i ∫e dt + K_d de/dt, or in Laplace form G_c(s) = K_p + K_i/s + K_d s = K_p(1 + 1/(T_i s) + T_d s).

- **Proportional:** reduces rise time; too much gain causes overshoot or instability; does not remove steady-state error.
- **Integral:** eliminates steady-state error for step inputs; can slow response and reduce stability margin.
- **Derivative:** anticipates error, adds damping, reduces overshoot; amplifies noise, so a practical derivative is filtered.
- Tuning methods: Ziegler-Nichols (ultimate gain/ultimate period or reaction curve), Cohen-Coon, and manual tuning.

**Exam tip:** Explain each term's effect on rise time, overshoot, settling time and steady-state error as a small table - it is a common question.

## Lead compensation

G_c(s) = (1 + αTs)/(1 + Ts), α > 1.

- Adds phase lead (positive phase) near 1/(T√α), improving phase margin and speed of response.
- Like derivative action: increases bandwidth, can amplify high-frequency noise.
- Design via Bode: choose the added phase to meet the desired phase margin, place the zero below the gain crossover and the pole above it.

## Lag compensation

G_c(s) = (1 + Ts)/(1 + βTs), β > 1.

- Adds attenuation at high frequency with a small phase lag; improves steady-state error by raising low-frequency gain.
- Design: place the pole and zero well below the gain crossover so the phase lag at crossover is small.
- Trade-off: slower response for better accuracy.

## Lag-lead compensation

Combines both: the lag section improves steady-state accuracy, the lead section restores phase margin and speed. Design is often done by first designing the lead part for the transient response and then the lag part for the error, iterating if needed.

## Design sequence (frequency domain)

1. Plot the uncompensated Bode diagram; read PM and GM.
2. Decide the steady-state error requirement → gain and lag choice.
3. Decide the desired PM → lead angle needed.
4. Compute α (or β), T, and the corner frequencies.
5. Replot and verify margins and bandwidth.

## Quick self-check

1. Which PID term removes steady-state error? - Integral.
2. What does a lead compensator improve? - Phase margin / speed.
3. Lag compensator trade-off? - Better accuracy but slower response.
