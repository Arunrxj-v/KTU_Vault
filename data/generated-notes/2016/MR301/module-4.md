# Linear Control Systems (MR301) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers compensation techniques for improving control-system performance and applies them in mechatronic case studies. It deals with PI, PD and PID controllers, PID tuning, lead, lag and lead-lag compensation, and the role of control in mechatronics.

## Need for cascade compensation
A plant alone often fails to meet specifications: it may be too slow, too oscillatory or have excessive steady-state error. Cascade compensation inserts a compensator in series with the plant to reshape the open-loop response, improving transient response, steady-state accuracy or stability margins.

## PI, PD and PID controllers
- **PI:** Gc = Kp(1 + 1/(Ti s)). It adds a pole at the origin and a zero at −1/Ti; it removes steady-state error for step inputs but reduces the stability margin.
- **PD:** Gc = Kp(1 + Td s). It adds a zero at −1/Td, giving phase lead and extra damping and speeding up the response, but it amplifies noise and leaves steady-state error.
- **PID:** Gc = Kp(1 + 1/(Ti s) + Td s). It combines both - integral action removes offset and derivative action damps oscillation.

## Tuning of PID controllers
The Ziegler-Nichols methods are standard. In the continuous-oscillation (closed-loop) method, set Ki and Kd to zero and increase Kp until sustained oscillation occurs at critical gain Ku with period Pu; then for PID use Kp = 0.6Ku, Ti = Pu/2 and Td = Pu/8 (for PI, 0.45Ku and Pu/1.2; for P, 0.5Ku). In the reaction-curve (open-loop) method, from the process reaction curve with delay L and time constant T: PID Kp = 1.2T/L, Ti = 2L, Td = 0.5L. Tuning gives a starting point; manual refinement is usual.

## Lead, lag and lead-lag compensation
- **Lead:** Gc = (1 + αTs)/(1 + Ts), α > 1. It adds phase lead near its centre frequency, improving the transient response and phase margin, at the cost of increased high-frequency gain (noise).
- **Lag:** Gc = (1 + Ts)/(1 + βTs), β > 1. It attenuates high frequencies, improving steady-state accuracy through higher low-frequency gain, at the cost of reduced bandwidth and margin.
- **Lead-lag:** a combination of both, used when transient and steady-state specifications must both be met.

## Control in mechatronics - case studies
Mechatronics integrates mechanical, electrical, sensor, actuator and control elements. In automatic temperature control, a sensor (thermistor or thermocouple) feeds back the temperature to a controller driving a heater or valve; on-off (thermostat) control is simple but oscillates, while PID gives smoother regulation. In automatic traffic-light control, an open-loop timer sequences the lamps, while a closed-loop version uses vehicle sensors to adjust green times. Automatic street-light control uses a photocell (LDR) to switch lamps at dusk and dawn - essentially an open-loop sensor-driven system, usually with hysteresis and a timer to prevent false switching.

## Quick self-check
1. What does integral action do to steady-state error? - It drives it to zero for a step input.
2. What is the main drawback of derivative action? - It amplifies high-frequency noise.
3. When is lag compensation preferred? - When steady-state accuracy matters more than speed.
