# MECHATRONICS (MET402) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats the control side of mechatronics: mathematical modelling of mechanical, electrical, fluid and thermal systems, open- and closed-loop control, and adaptive control for machine tools. It also covers microcontrollers and programmable logic controllers (PLCs), including ladder programming with timers, relays, counters and shift registers.

## System modelling
- Models come from physical laws and are built from basic elements.
- Mechanical: mass \(m\ddot{x} + c\dot{x} + kx = F\).
- Electrical: \(L\frac{di}{dt} + Ri + \frac{1}{C}\int i\,dt = v\).
- Fluid and thermal: resistance-capacitance forms, e.g. \(q = \Delta T/R\).
- Transfer function \(G(s) = \frac{\text{output}(s)}{\text{input}(s)}\).

## Open- and closed-loop control
- **Open loop**: no feedback; the output is not measured.
- **Closed loop**: error \(e = r - y\) drives a controller \(G_c(s)\), which drives the plant \(G_p(s)\), with a sensor in the feedback path.
- Typical elements: reference, error detector, controller (P, PI, PID), plant and sensor.
- PID: \(u = K_p e + K_i\int e\,dt + K_d\frac{de}{dt}\). Feedback improves accuracy and disturbance rejection but can cause instability.

## Adaptive controllers for machine tools
- Cutting conditions change with material, depth and tool wear, so fixed settings are sub-optimal.
- Types: model reference adaptive control (MRAC), self-tuning regulators and gain scheduling.
- Objectives: constant cutting force, maximum material-removal rate and longer tool life.

## Microcontrollers
- Architecture: CPU, RAM, flash/ROM, timers, ADC, GPIO, serial interfaces (UART, SPI, I2C) and interrupts.
- Selection: word length, peripherals, clock speed, power and cost.
- In mechatronics they read sensors via ADC, execute control loops, produce PWM for actuators and communicate with other nodes.

## PLC structure and I/O processing
- A rugged industrial controller built from a power supply, CPU, I/O modules and communication modules.
- It repeatedly scans: read inputs into the image table, execute the program, update outputs.
- I/O processing uses image tables, so outputs reflect the completed scan.

## PLC programming
- Languages: ladder diagram, instruction list, structured text and function block diagram.
- Elements: on-delay/off-delay timers, internal relays (marks), up/down counters and shift registers.
- In ladder logic, series contacts are AND, parallel contacts are OR, and a coil is an output.

## Ladder programs for specific purposes
- Start/stop latch: a seal-in contact keeps the output on after the start button.
- Traffic-light sequence: timers chained to change lamps in order.
- Counting and sorting: a counter with a shift register distributes parts to stations.

## Quick self-check
1. What is the difference between open- and closed-loop control? - Closed loop measures the output and corrects the error; open loop does not.
2. What does a PLC scan cycle consist of? - Reading inputs, executing the program and writing outputs, repeated continuously.
3. When is gain scheduling useful? - When plant behaviour changes with operating point, so controller gains are switched accordingly.
