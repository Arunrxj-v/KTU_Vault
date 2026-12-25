# Linear Control Systems (EE303) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies the earlier analysis to compensation and real-world case studies. It explains why cascade compensation is needed, how PI, PD and PID controllers shape the response, how a PID controller is tuned, and how lead, lag and lead-lag networks work. It closes with control systems in mechatronics and case studies such as temperature, traffic-light and street-light control.

## Need for cascade compensation
An uncompensated system may be stable yet too slow, too oscillatory, or inaccurate in steady state. Cascade compensation inserts a controller G_c(s) in series with the plant so that the open-loop transfer function G_c(s)G(s)H(s) meets the required margins and error specifications.
- Adjusting gain alone trades speed against stability.
- A compensator can reshape the root locus or the Bode plot to meet specifications simultaneously.
- Compensation is one of several options (feedback compensation and feedforward are others).

## PI, PD and PID controllers
- Proportional (P): u = K_p e. Increases speed; leaves steady-state error.
- Integral (I): u = K_i ∫e dt. Eliminates steady-state error for step inputs, adds a pole at the origin, tends to reduce stability.
- Derivative (D): u = K_d de/dt. Adds anticipation, increases damping, amplifies noise.
- PI: K_p(1 + 1/(T_i s)); improves steady-state accuracy.
- PD: K_p(1 + T_d s); improves damping and speed.
- PID: u = K_p e + K_i ∫e dt + K_d de/dt; combines all three effects.

**Exam tip:** Remember the physical effect of each term - examiners often ask which controller removes a given steady-state error without destabilising the system.

## Tuning of PID controllers
Tuning sets K_p, K_i and K_d for a given plant.
- Ziegler-Nichols closed-loop (ultimate sensitivity): with proportional action only, increase K until sustained oscillation; record ultimate gain K_u and period T_u, then use standard tables (PID: K_p = 0.6K_u, T_i = 0.5T_u, T_d = 0.125T_u).
- Ziegler-Nichols open-loop (reaction curve): use the process reaction rate and delay from the step response.
- Analytical tuning: place closed-loop poles at desired locations or optimise integral-error criteria such as ISE or IAE.
- Tuning rules are starting points; final values are adjusted by simulation or experiment.

## Lead, lag and lead-lag compensation
- Lead compensator G_c = (1 + αTs)/(1 + Ts), α > 1: adds positive phase near its corner frequencies, increases bandwidth and improves transient speed. Acts like PD.
- Lag compensator G_c = (1 + Ts)/(1 + αTs), α > 1: adds a pole closer to the origin, raises low-frequency gain to reduce steady-state error while attenuating high-frequency gain. Acts like PI.
- Lead-lag: combines both - lead for speed/margin, lag for accuracy.
- Design by Bode methods: choose the phase lead for the required phase margin, or place the lag zero an octave below the gain crossover frequency.

**Exam tip:** A lead compensator improves phase margin but raises the error constant only slightly; a lag compensator improves the error constant but reduces bandwidth.

## Control systems in mechatronics: case studies
Mechatronics combines mechanical, electrical, sensor and software subsystems under feedback control.
- Automatic temperature control: a sensor measures room/oven temperature, the controller compares it with the set point and drives a heater or cooler; a PID controller handles the thermal lag of the plant.
- Automatic traffic light control: timers or vehicle sensors sequence signal phases; closed-loop variants extend a green phase when queued vehicles are detected.
- Automatic street light control: a light-dependent resistor or photodiode measures ambient light, and a comparator with hysteresis switches the lamp on at dusk and off at dawn, avoiding chattering at the threshold.

**Exam tip:** For each case study, sketch the block diagram and identify plant, sensor, actuator, controller and disturbance - this earns the descriptive marks.

## Quick self-check
1. Which PID term removes the steady-state error to a step input? - The integral term.
2. What is the main effect of a lead compensator? - Increased phase margin and faster transient response.
3. In the Ziegler-Nichols ultimate-gain method, what two quantities are measured? - Ultimate gain K_u and oscillation period T_u.
