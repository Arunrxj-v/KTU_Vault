# Micro Mechatronic Systems (MRT292) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

A micro mechatronic system needs embedded computation to read sensors, execute control laws and drive actuators in real time. This module covers microcontroller architecture, digital control implementation, interfacing, and the system-integration issues that decide whether a prototype becomes a product.

## Microcontroller architecture

A typical microcontroller contains:

- **CPU** - executes instructions, with registers and an ALU.
- **Memory** - Flash for code, SRAM for data, EEPROM for parameters.
- **I/O ports** - digital input and output.
- **Timers and counters** - delay generation, input capture, PWM outputs.
- **ADCs and comparators** - sensor interfacing.
- **Serial interfaces** - UART, I2C, SPI, CAN.
- **Interrupt controller** - asynchronous event handling.
- **Watchdog and power management.**

**Exam tip:** A familiar diagram of a microcontroller with the above blocks labelled is commonly asked; practise drawing it.

## Digital control implementation

For a continuous PID law

`u(t) = Kp e(t) + Ki ∫e dt + Kd de/dt`

the discrete form using a sampling period `Ts` is

`u[k] = u[k-1] + Kp(e[k]-e[k-1]) + Ki Ts e[k] + (Kd/Ts)(e[k]-2e[k-1]+e[k-2])`

which is the velocity form, convenient because it avoids integral windup by clamping `u`.

Key points:

- Sampling period should be much shorter than the dominant plant time constant (10-20 samples per rise time is a common rule).
- Anti-windup, derivative filtering and output limiting are essential in practice.
- PWM converts a digital value into an average analog voltage: `Vavg = D * Vsupply`, where `D` is duty cycle.

## Interfacing sensors and actuators

- Sensor front ends: bridge + instrumentation amplifier + ADC, or digital sensors on I2C/SPI.
- Actuator drivers: H-bridge for DC motors, MOSFET drivers for solenoids, gate drivers for piezoelectric or electrostatic loads.
- Isolation and protection: optocouplers, flyback diodes, current limiting.
- Communication: UART for links, I2C for sensors, SPI for fast peripherals, CAN for industrial systems.

## Real-time considerations

Embedded control must meet deadlines, not just produce correct average results. Jitter from interrupts, blocking delays and poor buffering can destabilise a fast loop. Good practice is to keep interrupt service routines short, use timer-driven sampling, double-buffer shared data, and reserve the main loop for slow tasks.

## System integration

Even with correct components, a micro mechatronic system can fail at the integration stage because of:

- **Scale effects** - stiction, adhesion, damping and thermal noise.
- **Noise coupling** - digital switching into sensitive analog front ends; grounding and shielding matter.
- **Power and heat** - high-voltage actuation versus low-voltage logic.
- **Calibration drift and packaging stress.**

A sound design partitions analog and digital sections, provides test points, and includes self-test and calibration routines in firmware.

## Applications

Examples include a MEMS accelerometer with an embedded filter and threshold detector, a micromirror driver with closed-loop position control, and a lab-on-a-chip with temperature and flow regulation.

## Quick self-check

1. Write the discrete PID velocity form.
Answer: `u[k] = u[k-1] + Kp(e[k]-e[k-1]) + Ki Ts e[k] + (Kd/Ts)(e[k]-2e[k-1]+e[k-2])`.
2. What is PWM and what does its average output equal?
Answer: Pulse-width modulation; average voltage `Vavg = D * Vsupply` for duty cycle `D`.
3. Give two integration problems in micro mechatronic systems.
Answer: Stiction/adhesion at small scale, and electrical noise coupling from digital to analog circuits - plus packaging stress and thermal drift.
