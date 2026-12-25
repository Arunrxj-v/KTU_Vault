# LINEAR CONTROL SYSTEMS (MRT303) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Compensation shapes the open-loop transfer function so that transient and steady-state specifications are met simultaneously. This module covers the need for cascade compensation, PI/PD/PID controllers and their tuning, lead, lag and lead-lag networks, and mechatronics case studies.

## Need for cascade compensation
A compensator \(G_c(s)\) is inserted in cascade with the plant to satisfy specifications on damping, speed, steady-state accuracy and stability margins. Gain adjustment alone cannot usually satisfy all requirements because increasing gain improves steady-state error but reduces stability margin and increases overshoot.

## PI, PD and PID controllers
- **PI:** \(G_c=K_p(1+1/(T_i s))\) - the pole at the origin eliminates steady-state error, but it reduces phase margin and can slow the response.
- **PD:** \(G_c=K_p(1+T_d s)\) - the zero adds damping and speed and reduces overshoot, but derivative action amplifies noise.
- **PID:** \(G_c=K_p(1+1/(T_i s)+T_d s)\) - proportional action sets speed, integral action removes offset, derivative action damps the response.

**Exam tip:** PI improves steady-state accuracy; PD improves transient response; PID does both.

## Tuning of PID controller
- **Ziegler-Nichols closed-loop (ultimate gain) method:** increase \(K_p\) until sustained oscillation occurs; note ultimate gain \(K_u\) and period \(T_u\), then set \(K_p=0.6K_u\), \(T_i=0.5T_u\), \(T_d=0.125T_u\) for a classic PID.
- **Ziegler-Nichols open-loop (reaction curve) method:** from the process reaction curve with delay L and time constant T: \(K_p=1.2T/L\), \(T_i=2L\), \(T_d=0.5L\).
- **Manual tuning:** adjust \(K_p\), then \(T_d\), then \(T_i\) while observing the response.

## Lead, lag and lead-lag compensation
- **Lead:** \(G_c=K_c\frac{s+z}{s+p}\) with \(p>z\) - adds phase lead, increases bandwidth and speed, improves phase margin.
- **Lag:** \(G_c=K_c\frac{s+z}{s+p}\) with \(z>p\) - adds low-frequency gain to reduce steady-state error, at the cost of some phase lag.
- **Lead-lag:** product of both - lag for accuracy, lead for speed and stability.

**Exam tip:** In design problems, place the compensator zero to cancel a dominant plant pole where appropriate, then locate the pole using the angle criterion.

## Case studies in mechatronics
- **Automatic temperature control:** sensor (thermistor/thermocouple) → PID controller → heater/cooler. The plant is approximately first order plus dead time; integral action removes offset.
- **Automatic traffic light control:** timer/PLC sequencing with vehicle sensor feedback; switches between fixed-time and demand modes.
- **Automatic street light control:** an LDR provides feedback to switch lamps; hysteresis prevents chattering at dusk.

Role of control in mechatronics: it integrates sensors, actuators and a controller (microcontroller/PLC) to give mechanical systems precision, speed and autonomy.

## Quick self-check
1. Which controller eliminates steady-state error? → PI or PID (integral action).
2. Which compensation increases phase margin? → Lead.
3. In Ziegler-Nichols ultimate-gain tuning, what is measured? → Ultimate gain Ku and oscillation period Tu.
