# Electrical Technology (EE209) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module covers rotating AC machines - three-phase and single-phase induction motors, the synchronous motor - and small special machines such as stepper and servomotors. The central ideas are rotating magnetic field, slip and torque production.

## Three-phase induction motor: speed and slip

The stator produces a rotating magnetic field at synchronous speed N_s = 120f/P.

- Slip s = (N_s - N)/N_s, and rotor speed N = N_s(1 - s).
- Rotor frequency f_r = s·f.
- The rotor is not connected to any supply - emf is induced by the rotating field (hence "induction" motor).

**Past KTU question:** Define synchronous speed and slip of a three-phase induction motor; define slip and give its expression.

## Torque-slip characteristics and power stages

Torque is proportional to rotor input power divided by synchronous angular speed. The torque-slip curve rises linearly at small slip, peaks at s = R_2/X_2 (breakdown torque), and falls in the high-slip region.

Power stages: stator input P_1 → air-gap power P_ag = P_1 - stator losses → rotor copper loss = s·P_ag → mechanical power P_m = (1-s)P_ag → shaft output after friction and windage.

Worked example style: 500 V, 50 Hz, 975 rpm, input 40 kW, stator loss 1 kW, friction/windage 2 kW. N_s = 1000 rpm, s = (1000-975)/1000 = 0.025. Rotor input = 39 kW; rotor copper loss = 0.025 × 39 = 0.975 kW; P_m = 38.025 kW; shaft power = 36.025 kW; efficiency = 36.025/40 = 90%.

**Past KTU question:** Draw the torque-slip characteristics of a 3-phase induction motor; a 500 V, 50 Hz induction motor at 975 rpm - calculate slip, rotor copper loss, shaft power and efficiency; draw the power stages in a three-phase induction motor.

**Exam tip:** Always find synchronous speed from poles and frequency before computing slip - most errors start there.

## Single-phase induction motors

A single-phase supply produces a pulsating field, not a rotating one; it can be resolved into two equal counter-rotating fields, so starting torque is zero - the motor is not self-starting.

- Split-phase: auxiliary winding with high resistance, switched out by a centrifugal switch.
- Capacitor-start: capacitor in the auxiliary winding gives a phase shift and higher starting torque.
- Shaded-pole: small shaded ring delays flux in part of the pole.
- Universal motor: works on AC and DC (used in mixers, drills).

**Past KTU question:** Why is a single-phase induction motor not self-starting? Explain different types of single-phase induction motors; compare single-phase and three-phase induction motors.

## Synchronous motor

Runs exactly at synchronous speed, with the rotor field locked to the stator rotating field.

- Not self-starting - needs damper windings or an external prime mover to reach synchronism.
- Can operate at leading power factor by over-excitation; used for power-factor correction.
- Applications: constant-speed drives, compressors, power-factor improvement, synchronous condensers.

**Past KTU question:** Explain the working principle of a synchronous motor; give some applications of a synchronous motor.

## Stepper and servo motors

- Stepper motor: moves in discrete steps; step angle = 360°/(steps per revolution); types: variable reluctance, permanent magnet, hybrid. Applications: printers, CNC, robotics.
- AC servomotor: two-phase induction motor with high rotor resistance for linear torque-speed characteristics; applications: control systems, recorders, process control.

**Past KTU question:** Explain the working principle of stepper motor and write its applications; list the applications of AC servomotors.

## Speed control of induction motors

- Stator voltage control, pole changing, frequency control (V/f).
- Rotor resistance control and Kramer system (slip-power recovery): rotor slip power is rectified and fed back to the supply through a converter and a DC machine or inverter, improving efficiency at reduced speeds.

**Past KTU question:** Explain speed control of 3-phase induction motors using the Kramer system.

## Quick self-check

1. Slip at standstill? - s = 1 (N = 0).
2. Where does maximum torque occur? - At s = R_2/X_2.
3. Why is a synchronous motor used for power-factor correction? - Over-excitation makes it draw leading current.
