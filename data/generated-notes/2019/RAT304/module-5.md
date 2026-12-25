# Electric Drives And Control (RAT304) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 5 turns to AC and permanent-magnet motor drives: the BLDC motor, the PMSM, and the microcontroller-based control platforms used to run them. It closes with position control of servo systems, tying the feedback ideas of Module 1 to the power stages of Modules 3 and 4.

## BLDC versus DC motor

**Past KTU question:** Compare BLDC and normal DC motors.

- Brushes: a DC motor has brushes and a mechanical commutator; a BLDC motor is electronically commutated.
- Maintenance: BLDC has no brush wear, so it is longer-lived and quieter.
- Efficiency: BLDC is more efficient and has better power density.
- Control: DC is simple (voltage control); BLDC needs rotor-position sensing and an inverter.
- Cost: BLDC is more expensive for a given power, but has lower lifecycle cost.

A BLDC has a permanent-magnet rotor, a concentrated winding stator, and trapezoidal back emf.

## BLDC speed control with Hall sensors

**Past KTU question:** Explain how Hall sensors are used to achieve speed control in BLDC motors.

Three Hall sensors 120° apart detect rotor position and produce a 6-state code. Each state selects the correct pair of stator switches in the three-phase inverter, giving six-step commutation. Speed is measured from the Hall pulses (or from a tacho), compared with the reference, and the error adjusts the PWM duty of the inverter. A PI speed loop plus the commutation table is the classic BLDC controller.

**Past KTU question:** Illustrate speed control of the BLDC motor.

Reference speed → PI controller → current/torque limit → PWM duty → inverter → motor → Hall sensor feedback. Field weakening extends the speed range above the base speed.

## PMSM and sensorless control

The PMSM has a sinusoidal back emf and is driven with field-oriented control: the stator current is transformed to the d-q frame, the d-axis current is kept at zero (or negative for field weakening), and the q-axis current controls torque.

**Past KTU question:** Identify sensorless control in PMSM.

Sensorless control estimates rotor position and speed from measured currents and voltages, using back-emf observers, sliding-mode observers, or saliency-based high-frequency injection at low speed. It removes the encoder, reducing cost and wiring, but works poorly at very low speed with the back-emf method.

## Microcontroller-based drives

**Past KTU question:** Explain the principle of microcontroller-based permanent magnet synchronous motor drives.

A microcontroller samples the phase currents and DC-link voltage, executes the Park and Clarke transformations, runs the speed and current PI loops, and generates SVPWM signals for the inverter. Its timer captures encoder or Hall signals and its ADC handles current sensing. The same chip provides protection, communication and user interface.

**Past KTU question:** Outline microcontroller-based synchronous motor drives.

The microcontroller performs: position/speed estimation, field-oriented current control, PWM generation, fault handling and serial communication. For a synchronous motor with a wound field, it also regulates the excitation.

## Position control of a servo system

**Past KTU question:** Identify the position control of a servo system.

A cascade structure is used: the position error drives a speed reference; the speed error drives a torque/current reference; the current loop drives the inverter. Encoder (or resolver) feedback closes the position loop. Gains are tuned for bandwidth and damping without overshoot. This is used in CNC axes, robots and packaging machines.

**Exam tip:** Draw the nested loops with labels (position → speed → current) and name the feedback device at each level.

## Quick self-check

1. Why does a BLDC need commutation logic? Answer: it has no mechanical commutator, so the inverter must switch the windings according to rotor position.
2. What is the d-axis current set for maximum torque per ampere in a surface PMSM? Answer: id = 0.
3. Give one drawback of sensorless control. Answer: poor low-speed accuracy with back-emf-based methods.
