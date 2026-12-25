# Mechatronics (ME407) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module is about controlling the mechanical system once it is instrumented: building mathematical models of mechanical, electrical, fluid and thermal systems, understanding open- and closed-loop behaviour, using adaptive control on machine tools, and implementing control with microcontrollers and programmable logic controllers (PLCs).

## Mathematical models and system building blocks
A mathematical model relates inputs to outputs, usually as differential equations, transfer functions (output/input in the Laplace domain) or state-space equations. Analogous building blocks appear across domains:

- **Mechanical:** mass (F = m ẍ), spring (F = k x), damper (F = c ẋ).
- **Electrical:** inductance (v = L di/dt), resistance (v = i R), capacitance (i = C dv/dt).
- **Fluid:** resistance (pressure drop vs flow), capacitance (tank storage), inertance (fluid mass).
- **Thermal:** thermal resistance (ΔT per heat flow), thermal capacitance (heat stored per degree).

Because the equations are analogous, a mechanical system can be studied with an equivalent electrical circuit. **Exam tip:** write the differential equation first, then take Laplace transforms with zero initial conditions to get the transfer function.

## Open-loop and closed-loop control
An **open-loop** system applies a fixed input without checking the output - simple, cheap, but sensitive to disturbance and parameter change. A **closed-loop** system measures the output, compares it with the set point (error e = r − y) and acts on the error. Standard elements are the reference, comparator, controller, plant, sensor and feedback path. Closed loop gives accuracy and disturbance rejection but can become unstable.

The PID controller is the workhorse: u = Kp e + Ki ∫e dt + Kd de/dt. Proportional action reduces error, integral action removes steady-state error, derivative action damps the response and improves stability margins.

## Adaptive controllers for machine tools
Adaptive control adjusts controller parameters (or the machining variables) in real time to changing conditions such as tool wear, material hardness or cutting depth. It improves productivity and surface finish and protects the tool by using sensor feedback (force, vibration, spindle power) to modify feed or speed - a higher-level "intelligent" layer over the servo loop.

## Microcontrollers
A microcontroller is a complete computer on a chip: CPU, RAM, ROM/flash, timers, counters, and I/O peripherals (ADC, PWM, UART, SPI, I²C). Its architecture is described by word length, instruction set, clock, memory organisation (Harvard or von Neumann) and peripherals. In mechatronics it reads conditioned sensor signals, runs control algorithms, drives actuators (often with PWM) and communicates with a supervisory system. Selection criteria: I/O count, processing speed, memory, power consumption, cost and environment.

## PLCs: structure and operation
A PLC is an industrial digital controller built for rugged environments. **Basic structure:** power supply, CPU with memory, input modules, output modules and communication interface. It executes a cyclic scan: read inputs into the input image table, solve the ladder program rung by rung, update outputs, then do housekeeping - the scan cycle time determines response speed.

**Programming elements:**
- **Timers:** on-delay (TON) and off-delay (TOF), with preset and accumulated values.
- **Internal relays:** auxiliary bits that store intermediate logic states.
- **Counters:** count up/down events and compare with a preset.
- **Shift registers:** move bit patterns for sequencing and tracing.

**Ladder programs** are written with contacts (examine-if-closed/open), coils and function blocks. A motor start/stop circuit with seal-in, a traffic-light sequencer and a conveyor counting box are classic exercises. **Exam tip:** for a ladder question, draw the rungs, label addresses (I0.0, Q0.0, T1), and explain the scan logic.

## Quick self-check
1. Give the transfer function of a mass-spring-damper. - X(s)/F(s) = 1/(m s² + c s + k).
2. What does integral action do in a PID controller? - Eliminates steady-state error.
3. Which PLC memory area stores the state of input devices during a scan? - The input image table.
