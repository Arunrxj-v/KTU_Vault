# Advanced Control Theory (EE304) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module reviews controller structures (feedforward, feedback, cascade, P, PI, PID), the realisation and Bode-plot design of lag, lead and lag–lead compensators, and Ziegler–Nichols tuning of P, PI and PID controllers.

## Types of controllers
- **Feedforward:** acts on a measured disturbance before it affects the output; needs a disturbance model and has no feedback correction.
- **Feedback:** acts on the error between reference and output; robust to parameter changes but reacts only after an error appears.
- **Cascade:** an outer slow loop sets the setpoint of an inner fast loop; disturbances in the inner loop are rejected early.
- **P controller:** u = Kp·e; reduces error but leaves a steady-state offset for a type-0 plant.
- **PI controller:** u = Kp(e + (1/Ti)∫e dt); eliminates steady-state error and adds a zero at −1/Ti, but reduces phase margin and can worsen stability.
- **PID controller:** u = Kp(e + (1/Ti)∫e dt + Td·de/dt); derivative action adds damping and speeds the response, but is sensitive to noise.

## Compensator realisation
- **Lag:** G_c(s) = (1 + T s)/(1 + α T s), α > 1; the pole is closer to the origin than the zero; it reduces high-frequency gain and phase, and is used to improve steady-state error.
- **Lead:** G_c(s) = (1 + α T s)/(1 + T s), α > 1; the zero is closer to the origin; it adds phase lead, increases bandwidth and improves the transient response.
- **Lag–lead:** G_c = ((1+α1T1s)(1+T2s))/((1+T1s)(1+α2T2s)); the lag part gives low-frequency accuracy and the lead part gives high-frequency stability.
- Realisation uses passive RC networks (with an op-amp to avoid loading) or active op-amp circuits (inverting or non-inverting).

## Bode-plot design of compensators
- **Lead design:** from the desired phase margin, find the required phase lead φ_m and the frequency ω_m where it is applied; set α = (1 + sin φ_m)/(1 − sin φ_m) and T = 1/(ω_m√α); then check the loop gain.
- **Lag design:** place the zero about a decade below the crossover (or where the phase margin must be preserved) and the pole to give the required low-frequency gain; the pole–zero ratio must not erode the phase margin.
- **Lag–lead design:** use the lead part for the transient response and the lag part for low-frequency gain.
- Always re-evaluate the closed-loop phase margin, gain margin and stability after adding the compensator.

**Exam tip:** In a Bode design numerical, state the desired PM, the measured PM and the phase to be added (with 5–10° safety) before computing α.

## Ziegler–Nichols tuning
- **Closed-loop (ultimate gain) method:** set Td = 0 and Ti = ∞; increase Kp until sustained oscillation; record the ultimate gain K_u and period T_u. Then:
  - P: Kp = 0.5·K_u
  - PI: Kp = 0.45·K_u, Ti = T_u/1.2
  - PID: Kp = 0.6·K_u, Ti = T_u/2, Td = T_u/8
- **Open-loop (process reaction) method:** from the step response find the delay L and slope R; for PID, Kp = 1.2/(R·L), Ti = 2L and Td = 0.5L (classic Z–N table).
- Tuning gives a fast but oscillatory response; refine it for robustness.

## Quick self-check
1. What is the main benefit of derivative action? — It adds damping and speeds up the transient response.
2. When is a lead compensator preferred? — When the phase margin or transient response must be improved.
3. Give the Z–N closed-loop PID settings. — Kp = 0.6·Ku, Ti = Tu/2, Td = Tu/8.
