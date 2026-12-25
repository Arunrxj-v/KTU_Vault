# Special Electrical Machines And Application (MRT434) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces special electrical machines used for precise motion in automation, starting with stepper motors. It covers their construction, the step sequences of different types, torque-speed behavior, drive circuits and their role in open-loop positioning.

## Stepper motor basics
A stepper motor converts a sequence of electrical pulses into discrete angular steps. Its rotor position is determined by the excitation pattern, so position can be counted from the number of pulses - no feedback is required for many applications.

Key points:
- Step angle: theta = 360 / (m * N), where m is the number of phases and N the number of rotor teeth (or the number of steps per revolution).
- Resolution is commonly 1.8 degrees (200 steps/rev), 0.9 degrees or 7.5 degrees.
- Holding torque keeps the rotor in place when the winding is energized.

## Types of stepper motors
- **Variable reluctance (VR):** soft-iron toothed rotor aligns with the excited stator poles; no permanent magnet.
- **Permanent magnet (PM):** magnetized rotor with claw-pole stator; large step angles, simple and cheap.
- **Hybrid:** combines a toothed rotor with axial permanent magnets; the most common industrial type, with fine step angles and good torque.

Key points:
- VR motors have fast response but low torque.
- PM motors are used in printers and small mechanisms.
- Hybrid motors dominate CNC and positioning applications.

**Exam tip:** compare the three types by rotor construction, step angle and torque.

## Step sequences
For a two-phase bipolar motor with phases A and B:
- **Full step (one phase on):** A, B, A', B'.
- **Full step (two phases on):** AB, A'B, A'B', AB' - gives more torque.
- **Half step:** alternates one and two phases on, doubling resolution.
- **Microstepping:** sinusoidal currents in each phase divide a full step into many micro-steps, giving smooth motion and higher effective resolution.

Key points:
- Microstepping improves smoothness but not necessarily absolute accuracy.
- Direction is reversed by reversing the sequence.

**Exam tip:** write the excitation table for a 2-phase motor and show the half-step sequence.

## Torque-speed characteristics
Stepper torque falls with speed because the winding current cannot build up fast enough through the inductance L and resistance R (electrical time constant tau = L/R).

- **Pull-in torque:** the load the motor can start and follow without losing steps.
- **Pull-out torque:** the maximum load it can follow once running.
- **Resonance:** oscillatory response at certain step rates, cured by microstepping or damping.

Key points:
- The pull-in region lies below the pull-out curve.
- Higher supply voltage shortens current rise time and improves high-speed torque.
- Inertia and friction of the load must be matched to the motor.

## Drive circuits
- **L/R drive:** simple resistor in series limits current; wasteful.
- **Chopper (constant-current) drive:** switches the winding on/off to regulate current; efficient and fast.
- **Bipolar H-bridge:** each phase driven in both directions.
- **Unipolar drive:** centre-tapped winding, simpler transistors, lower torque.

Key points:
- Freewheeling diodes protect the switches from inductive spikes.
- Current reference set by microstepping lookup tables (sine/cosine).

## Applications and limitations
Applications: 3D printers, CNC axes (light), plotters, packaging, valve actuators, cameras, textile machines.

Limitations:
- Loss of synchronism (skipped steps) if overloaded - no inherent feedback.
- Low torque at high speed.
- Inefficiency and heating at holding.
- Closed-loop stepper drives add an encoder to detect and correct stalls.

**Exam tip:** explain why stepper motors suit many automation axes but where a servo is preferable.

## Quick self-check
1. Write the step-angle formula. Answer: theta = 360/(m*N).
2. What is the difference between pull-in and pull-out torque? Answer: pull-in is the start/follow limit; pull-out is the running limit.
3. What does microstepping achieve? Answer: smoother motion and finer effective resolution by sinusoidal phase currents.
