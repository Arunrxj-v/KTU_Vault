# Special Electric Machines (EET426) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
A stepper motor converts digital pulses into discrete angular steps, making it the natural actuator for open-loop position control. This module covers the main stepper types, step angle and resolution, drive winding arrangements, and the pull-in/pull-out characteristics that decide whether a motor can follow a pulse train.

## Stepper motor basics and classification
A stepper motor rotates by a fixed step angle for each input pulse.
- Variable reluctance (VR): toothed soft-iron rotor, no permanent magnet; torque by reluctance.
- Permanent magnet (PM): magnetised rotor; detent torque and higher torque.
- Hybrid: PM rotor with toothed end caps; best resolution and torque, the most common type.
- Step angle θs = 360°/(k·m·Nr), where m is the number of phases, Nr the rotor teeth and k = 1 for VR, k = 2 for PM/hybrid.
- Resolution = 360°/θs steps per revolution.

Example: a hybrid motor with 50 rotor teeth and 2 phases has θs = 360/(2×2×50) = 1.8°, i.e. 200 steps/rev.

**Past KTU question:** Define step angle and resolution.

**Past KTU question:** A stepper motor is designed to have three phases and six poles; if it has Nr rotor teeth, find its resolution. (Use resolution = 360°/θs; for a VR motor θs = 360°/(m·Nr), so resolution = m·Nr steps/rev.)

## Variable reluctance and multistack steppers
- The VR rotor aligns with the excited stator poles to minimise reluctance.
- Multistack VR: several stator/rotor stacks along the shaft, teeth offset by a fraction of a tooth pitch; energising one phase aligns one stack, giving a smaller step angle.
- Advantages: low inertia, no detent torque; disadvantage: low torque.

**Past KTU question:** Explain Multistack Variable Reluctance Stepper Motor.

## Monofilar and bifilar windings
- Monofilar: one winding per phase; current direction sets pole polarity, so a bipolar drive is needed.
- Bifilar: two windings per phase wound in opposite senses; energising one or the other sets polarity, allowing a unipolar drive.
- Bifilar uses more copper with poorer winding utilisation, but simpler switching.

**Past KTU question:** Distinguish between monofilar and bifilar windings.

## Modes of operation
- One-phase-on (wave drive): low torque, simple.
- Two-phase-on (full step): highest torque for a given current.
- Half-step: alternates between the two and doubles resolution.
- Microstepping: sinusoidal phase currents give fine interpolation.

**Past KTU question:** With neat diagrams describe the modes of operation of Permanent Magnet Stepper Motors.

## Pull-in, pull-out and dynamic characteristics
- Pull-in torque: the maximum torque at which the motor can start and synchronise at a given pulse rate without losing steps.
- Pull-out (slewing) torque: the maximum torque after the motor is accelerated to that pulse rate.
- The pull-in curve lies below the pull-out curve; operating between them requires ramping.
- Dynamic characteristics plot torque against speed for different drive modes and show resonance and step-response oscillation.
- Inertia matching and damping improve performance.

**Past KTU question:** Explain the pull-in and pull-out characteristics of stepper motors with neat sketches.

**Past KTU question:** Draw and explain the dynamic characteristics of the stepper motor.

## Drives and applications
- Drives: L/R unipolar, bipolar H-bridge, constant-current chopper.
- Applications: printers, CNC machines, robotics, disk drives, valve control.
- Advantages: precise digital positioning without feedback; limitations: low torque, resonance, torque falls with speed.

## Quick self-check
1. Step angle of a hybrid motor with 50 rotor teeth and 2 phases? - 360/(2×2×50) = 1.8°.
2. Monofilar versus bifilar? - Monofilar: one winding per phase, bipolar drive; bifilar: two opposing windings per phase, unipolar drive.
3. What is pull-in torque? - The maximum torque at which the motor can start and synchronise at a given pulse rate.
