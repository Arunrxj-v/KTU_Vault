# Electrical Drives & Control For Automation (EE311) - Module 6
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module studies stepper motors in detail - construction variants, comparison, torque-speed characteristics and control - and then surveys the controllers used in automation: servo control, digital controllers, DSP-based motor controllers, axis and machine-tool controllers and programmable logic controllers.

## Stepper motor principle
A stepper motor converts a sequence of electrical pulses into discrete angular steps. Each pulse advances the rotor by one step angle, commonly 1.8°, 7.5° or 15°, so position is controlled without feedback by counting pulses. Step angle = 360° / (steps per revolution). Direction depends on the pulse sequence.

## Types
- **Single-stack variable reluctance (VR):** a toothed soft-iron rotor pulled towards excited stator poles; small step angle, low inertia, no permanent magnet, but low torque.
- **Multistack variable reluctance:** several toothed discs on one shaft, each stack with its own stator phases; higher torque than single-stack.
- **Hybrid stepper:** combines a permanent-magnet rotor with toothed structure, giving high torque and small step angle (commonly 1.8°); the most widely used in positioning.
- **Linear stepper motor:** rotor produces straight-line motion instead of rotation; used in printers and pick-and-place axes.

## Comparison
VR motors are simple, cheap and fast but have low torque and no detent torque. Hybrid motors give high holding torque, good accuracy, but higher cost and inertia. Multistack VR improves torque over single-stack. Selection depends on required torque, step resolution and speed.

## Torque-speed characteristics
At low speeds the motor follows every pulse (pull-in region). At higher speeds it can follow the pulse train only if load torque is below the **pull-out torque**; between the pull-in and pull-out curves the motor can run but cannot start directly. Torque falls as step rate rises because winding inductance limits current rise. Resonances and mid-band instability can cause loss of steps.

## Control of stepper motors
- Drive circuits: unipolar (centre-tapped winding) or bipolar (H-bridge), with switching transistors.
- Stepping modes: full step (one or two phases), half step (doubles resolution), microstepping (sinusoidal currents give fractions of a step).
- Control: a controller generates the pulse sequence, direction signal and enable; closed-loop control with an encoder can detect missed steps.

## Controllers for automation
- **Servo control:** a closed loop with position, speed and current loops; error drives the actuator until the feedback matches the command. Used in robotics and CNC axes.
- **Digital controllers:** implement control laws in discrete time (sampling, z-transform, PID); easy to tune and network.
- **Advanced control systems:** adaptive, model-based and fuzzy/neural control for nonlinear plants.
- **Digital signal processors (DSPs):** fast multiply-accumulate lets a DSP run field-oriented control of AC motors at high sampling rates.
- **Motor controllers:** integrated units that regulate voltage, current and speed; **axis controllers** coordinate one machine axis; **machine-tool controllers** coordinate several axes with interpolation (CNC).
- **Programmable logic controllers (PLCs):** rugged industrial computers executing ladder logic; scan cycle = read inputs, execute program, update outputs. Used for sequencing, interlocks and plant automation.

**Exam tip:** Distinguish holding torque, pull-in torque and pull-out torque - a common short-answer question.

## Quick self-check
1. How is the step angle calculated? 360° divided by the number of steps per revolution.
2. What is the pull-out torque? The maximum torque at a given step rate at which the motor can run without losing steps.
3. What is the PLC scan cycle? Read inputs, execute the program, update outputs - repeated continuously.
