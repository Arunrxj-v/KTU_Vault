# Electrical Machines & Drives (MRT201) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats electrical drives: their advantages and parts, how a drive is chosen, the status of DC and AC drives, drive dynamics with torque equations, multi-quadrant operation, load torque classification, steady-state stability and load equalisation.

## Electrical drives: advantages and parts
An electrical drive is an electromechanical system for motion control built around an electric motor. Advantages: efficient, clean, quiet, flexible speed control, low maintenance, wide power range, renewable integration.

Parts:
- **Motor** - converts electrical to mechanical energy.
- **Power converter/modulator** - rectifier, inverter, chopper.
- **Control unit** - closed-loop speed/torque/position control.
- **Mechanical load** - the driven machine.
- **Sensing** - speed, current, position feedback.

## Choice of electric drive
Selection criteria: load torque-speed requirements, power rating, duty cycle, speed range, control accuracy, environment, reliability, cost and energy efficiency. The motor's torque-speed capability must envelope the load's requirement.

## Status of DC and AC drives
DC drives: simple torque control, historically dominant, but brushes and maintenance limit them. AC drives (induction and PMSM) with modern inverters (VFDs) now dominate industry thanks to rugged motors, efficiency and vector control. DC drives remain in some traction and older installations.

## Dynamics: fundamental torque equations
For a rotating system: T - TL = J·(dω/dt) + B·ω, where T is motor torque, TL load torque, J moment of inertia and ω angular speed. In rpm terms: T - TL = (2π/60)·J·(dN/dt).

Tiny example: J = 0.5 kg·m², T = 20 N·m, TL = 10 N·m gives dω/dt = 20 rad/s².

**Exam tip:** derive and apply T - TL = J dω/dt; numericals with J and a speed ramp are standard.

## Speed-torque conventions and multi-quadrant operation
Quadrants of the torque-speed plane:
- **I:** speed positive, torque positive - forward motoring.
- **II:** speed positive, torque negative - forward braking (regeneration).
- **III:** speed and torque negative - reverse motoring.
- **IV:** speed negative, torque positive - reverse braking.

Multi-quadrant drives (dual converters or reversible choppers) allow motoring and braking in both directions - essential for hoists, EVs and machine tools.

## Components and classification of load torque
Load torque components: friction (constant or speed-dependent), gravity (position-dependent) and inertia during acceleration.

Classification:
- **Constant torque** loads (conveyors, hoists) - torque independent of speed, power ∝ speed.
- **Constant power** loads (machine-tool spindles) - torque falls as speed rises.
- **Fan/pump** loads - torque ∝ speed², power ∝ speed³.

## Steady-state stability
Equilibrium occurs at T = TL. It is stable if a small speed increase produces T < TL (a net decelerating torque), i.e. dT/dN < dTL/dN at the operating point. Induction motors are stable on the rising part of their torque-slip curve; instability appears beyond pull-out torque.

## Load equalisation
For loads with fluctuating torque (punch presses, rolling mills), a flywheel or the motor's own inertia smooths the torque demand, letting a smaller motor handle peaks. Energy is stored as kinetic energy during light load and released during peaks - this is load equalisation.

**Exam tip:** explain flywheel energy storage E = ½Jω² for the load-equalisation question.

## Quick self-check
1. Write the drive torque equation. T - TL = J dω/dt (+Bω).
2. Which quadrant is regenerative braking while moving forward? Quadrant II.
3. What load torque law applies to a fan? T ∝ N² (P ∝ N³).
