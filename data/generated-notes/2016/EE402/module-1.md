# SPECIAL ELECTRICAL MACHINES (EE402) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces stepper motors: the principle of discrete-step operation, the main types and their construction, winding and excitation modes, static and dynamic characteristics, control strategies and applications.

## Basic principle
A stepper motor converts a digital pulse train into discrete angular motion. The rotor aligns with the magnetic field produced by the energised stator phases; energising phases in sequence moves the field (and rotor) one step at a time. Step angle depends on phases and rotor teeth:

`β = 360° / (m · N_r)`

where m is the number of stator phases and N_r the number of rotor teeth. With m = 4 and N_r = 50, β = 1.8° and there are 200 steps per revolution. Position is open-loop controlled by counting pulses.

## Types
- **Variable reluctance (VR):** a soft-iron toothed rotor with no magnet; the rotor teeth align with the energised stator poles to minimise reluctance. Simple and robust, low detent torque, but low torque per volume.
- **Permanent magnet (PM):** a radially magnetised permanent-magnet rotor, often with claw-pole stator; larger step angle (e.g. 7.5°), good detent torque.
- **Hybrid:** combines a toothed rotor with an axial permanent magnet between two rotor cups; small step angles (1.8°, 0.9°), high torque and high resolution. The most common industrial type.

**Comparison:** VR has no detent torque and simple construction; PM is inexpensive with moderate resolution; hybrid gives the best torque and precision but is heavier and costlier.

## Winding and excitation modes
- **Monofilar winding:** one winding per phase, each phase driven independently.
- **Bifilar winding:** each phase has two parallel halves; energising both gives full torque, one gives reduced torque, and the arrangement allows simpler drive circuits with fewer switches.

**Modes of excitation:**

- **One-phase-on (full step):** one phase energised at a time; high accuracy, lower torque.
- **Two-phase-on (full step):** two phases energised; higher torque, rotor sits between poles.
- **Half-step:** alternates one and two phases; doubles resolution and gives smoother motion.
- **Micro-stepping:** phase currents are sinusoidally shaped to place the rotor between full steps, giving very fine resolution, smoother motion and reduced resonance.

## Static and dynamic characteristics
- **Static torque-angle curve:** holding torque (maximum at offset angle), detent torque (with no excitation, PM/hybrid), and step position accuracy.
- **Dynamic characteristics:** pull-in torque (start without missing steps), pull-out torque (maximum at a given speed while running), slew range (after acceleration), and resonance regions.
- Starting a load requires a torque within the pull-in curve; at higher speeds the drive must accelerate through the slew range.

## Control
- **Open-loop:** pulse counting, simple and cheap, but can lose steps if overloaded.
- **Closed-loop:** an encoder or resolver feeds back position, allowing step-loss detection, higher speed and better torque utilisation.

## Applications
Printers, plotters, CNC positioning, robotics, disk drives, textile and packaging machinery, valve control, camera platforms.

## Quick self-check
1. *A 4-phase hybrid stepper has 50 rotor teeth. What is its step angle?* β = 360/(4×50) = 1.8°, i.e. 200 steps/rev.
2. *What is the difference between pull-in and pull-out torque?* Pull-in is the torque a motor can start and follow without losing steps; pull-out is the maximum running torque before it stops following.
3. *Why use micro-stepping?* It gives finer resolution, smoother motion and less resonance by sinusoidally shaping phase currents.
