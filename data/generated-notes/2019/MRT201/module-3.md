# Electrical Machines & Drives (MRT201) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces special electrical machines - universal, stepper, servo and synchronous motors - and the basics of power electronics: the SCR, controlled rectifiers and inverters.

## Universal motor
A universal motor is a series-wound DC motor designed to run on either AC or DC. On AC both field and armature currents reverse together, so torque keeps its direction. It has a brush commutator, high starting torque, high speed and compact size, but brush wear and sparking; used in drills, mixers and vacuum cleaners. Speed varies roughly with voltage/flux.

## Stepper motor
A stepper motor moves in fixed angular increments per pulse. Types: **variable reluctance**, **permanent-magnet** and **hybrid**. Operation: the driver energises phases in sequence (full step, half step, microstep), and the rotor aligns with the excited field. Step angle θ = 360°/Nsteps. Advantages: open-loop position control, digital interface, high holding torque at standstill. Disadvantages: missed steps under overload, resonance, lower efficiency. Used in printers, CNC and robotics.

**Exam tip:** step-angle calculation and the open-loop advantage are common questions.

## Servomotor
A servomotor is a motor plus feedback (encoder/resolver) and a controller forming a closed-loop system. DC servo motors (permanent-magnet, low inertia) and AC servo motors (PMSM) give fast, accurate response for robotics, CNC axes and antenna positioning. Mechanism only: command → error → controller → motor → sensor feedback → correction.

## Synchronous motor
A synchronous motor runs exactly at synchronous speed Ns = 120f/P. The rotor (field or PM) locks with the rotating stator field. It needs a starting mechanism (damper windings or VFD) because it has zero starting torque. It can operate at leading power factor (over-excitation) for power-factor correction. Applications: compressors, power-factor correction, precision drives.

## Introduction to power electronics: the SCR
The **SCR (silicon controlled rectifier)** is a four-layer PNPN thyristor with anode, cathode and gate.
- **Symbol:** diode-like with a gate terminal.
- **Construction:** four layers P-N-P-N forming junctions J1-J3.
- **Modes of operation:** forward-blocking (J2 blocks), forward-conduction after a gate pulse, reverse-blocking.
- **V-I characteristics:** latching current (just after turn-on), holding current (minimum to stay on), breakover voltage.
- Turned on by a gate pulse; turned off when anode current falls below holding current (natural commutation in AC circuits).

**Exam tip:** draw the V-I characteristic with latching and holding currents labelled - a guaranteed question.

## Rectifiers
Rectifiers convert AC to DC.
- **Single-phase half-wave controlled rectifier with R load:** for firing angle α, average output Vo = (Vm/2π)(1 + cosα); the thyristor conducts from α to π.
- **Fully controlled bridge rectifier with R load:** two thyristors conduct each half cycle, giving Vo = (Vm/π)(1 + cosα), twice the half-wave value.
- **Inverter:** converts DC to AC (square wave, PWM), used in motor drives and EV inverters.

## Quick self-check
1. What are the latching and holding currents of an SCR? Latching: minimum anode current to stay on after gate removal; holding: minimum to remain conducting.
2. Give the average output of a half-wave controlled rectifier with R load. Vo = (Vm/2π)(1 + cosα).
3. Name two stepper motor types. Variable reluctance and hybrid (PM also).
