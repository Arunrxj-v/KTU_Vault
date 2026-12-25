# Electric Drives And Control (RAT304) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 1 introduces electric drive systems: the motor, the load, the transmission and the controller. It covers the benefits of drives, the components of servo systems, motor selection and sizing, and the main types of stepper and servo motors.

## What an electric drive is

An electric drive is an assembly of an electric motor, a power converter, a controller and the mechanical load. The controller adjusts voltage, frequency or current so that the motor produces the torque demanded by the load.

**Past KTU question:** Describe the advantages of electric drives.

- Clean, quiet and efficient compared with engine drives.
- Wide speed and torque range, fast response and precise control.
- Low maintenance, long life and easy automation.
- Flexible power source and braking (regenerative) capability.
- Compact and can be distributed remotely.

**Past KTU question:** List the benefits of drives in motor control.

Process control, energy savings (variable speed instead of throttling), soft starting, accurate positioning, overload protection and reduced mechanical wear.

## Drive system components and servo systems

**Past KTU question:** With neat diagrams, explain the mechanism of the drive system in motor control. Describe the types of servo motors. Explain the selection criteria of motors.

A typical drive has a power source, a converter (rectifier, DC link, inverter), a motor, a mechanical transmission and a sensor feeding back to a controller. The controller compares the reference and feedback and produces the switching signals.

- Servo motor types: DC servo motors (brushed, with permanent magnets and a tachometer), AC servo motors (brushless PMSM or BLDC), and stepper motors for open-loop positioning.
- Selection criteria: required torque and speed, duty cycle and thermal capacity, inertia matching, accuracy and resolution, environment, voltage supply, cost and reliability.

**Past KTU question:** What are the components of a servo system?

Reference input, error detector, controller/amplifier, servo motor, mechanical load, and feedback sensor (encoder, resolver, tachometer). The loop is closed so that the output follows the reference.

## Sizing of servomotors

**Past KTU question:** Explain the concept of sizing of servomotors.

Sizing means matching the motor to the load: calculate the load torque (friction, gravity, cutting force), accelerate the total inertia (motor + load reflected through the gear ratio), and check the thermal RMS torque over the duty cycle. The motor must satisfy

Trms = √((ΣTᵢ²tᵢ)/(Σtᵢ)) ≤ rated torque,

and the peak torque must exceed the acceleration demand. Inertia ratio (load/motor) is usually kept below about 5–10 for good response.

## Stepper motors

**Past KTU question:** List different types of stepper motors.

- Variable reluctance stepper: soft-iron rotor, no permanent magnet.
- Permanent magnet stepper: magnetised rotor, often claw-pole construction.
- Hybrid stepper: toothed rotor with a permanent magnet, good torque and resolution.

A stepper moves in fixed steps; step angle = 360°/(m·Nr) for a motor with m phases and Nr rotor teeth. It is open-loop but can lose steps under overload.

## Servo motor drive mechanism

**Past KTU question:** Identify the position control of the servo system.

In position control the reference angle is compared with the encoder feedback; the error drives the speed reference, and the speed loop drives the current loop. Cascaded loops (current → speed → position) give stability and accuracy. A servo drive may use field-oriented control for AC motors so that torque is proportional to the q-axis current.

## Quick self-check

1. Give two advantages of electric drives. Answer: efficient and easy to control over a wide speed range.
2. What is inertia matching? Answer: keeping the reflected load inertia close to the motor inertia for good dynamics.
3. Step angle of a 3-phase hybrid stepper with 50 rotor teeth? Answer: 360/(3 × 50) = 2.4°.
