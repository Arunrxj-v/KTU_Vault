# Drives And Control System For Automation (MRT393) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces electric drive systems as the actuation backbone of industrial automation. It covers the torque-speed characteristics of loads, the power-electronic converters that feed motors, and the basic closed-loop structure of a drive.

## What is an electric drive?
An electric drive is an electromechanical system that converts electrical energy into controlled mechanical motion. A complete drive has four parts:
- **Motor:** converts electrical power to torque.
- **Power converter:** conditions the supply (rectifier, inverter, chopper).
- **Controller:** compares a reference with feedback and computes the switching or firing command.
- **Sensors and load:** measure speed, current, position and drive the mechanical process.

Key points:
- Drives allow speed, torque and position to be varied continuously.
- The mechanical load determines the required torque-speed profile.
- Automation systems rely on drives for conveyors, robots, pumps, machine tools and packaging lines.

## Load characteristics and drive sizing
The motor torque must overcome the load torque plus the inertial torque:

T(motor) = T(load) + J * d(omega)/dt

Typical load torque profiles:
- **Constant torque** (conveyors, hoists): torque independent of speed.
- **Quadratic torque** (fans, pumps): torque proportional to speed squared.
- **Constant power** (machine-tool spindles at high speed): torque falls as speed rises.

Key points:
- Drives are rated by power, continuous torque and overload capability.
- Four-quadrant operation means motoring and braking in both directions of rotation.
- Regenerative braking returns energy to the supply when the load overhauls the motor.

**Exam tip:** sketch the torque-speed plane with quadrants I-IV and label motoring/generating.

## Power electronic converters
Modern drives use power semiconductor switches (IGBT, MOSFET, thyristor) to shape voltage and frequency.

- **Rectifier:** converts AC to DC (diode bridge or controlled thyristor bridge).
- **DC chopper:** steps DC voltage up or down for DC motor control.
- **Inverter:** synthesizes variable-frequency, variable-voltage AC from a DC link using PWM.

Key points:
- PWM controls both amplitude and frequency of the fundamental output.
- The DC link capacitor smooths the rectified voltage.
- Switching losses and harmonics are the main design trade-offs.

## Closed-loop drive control
A typical drive uses a cascade: an outer speed loop and an inner current (torque) loop.

- The speed error feeds a PI controller that produces a torque reference.
- The current loop regulates the motor current quickly, protecting the converter.
- Position control adds an outer loop for servo applications.

Key points:
- Current limiting prevents overcurrent during acceleration.
- Encoders or resolvers provide speed and position feedback.
- Field orientation lets AC motors behave like separately excited DC motors.

**Exam tip:** draw the nested loops and state the bandwidth ordering: current loop fastest, then speed, then position.

## Quick self-check
1. What are the four main parts of an electric drive? Answer: motor, power converter, controller, sensors/load.
2. Which load torque varies with the square of speed? Answer: fan and pump loads.
3. Why is the current loop innermost? Answer: it must respond fastest for protection and torque control.
