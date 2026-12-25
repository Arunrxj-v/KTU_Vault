# Mechatronics (BM362) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Actuators convert controller output into physical action - motion, force or flow. This module covers electrical, hydraulic and pneumatic actuators, the drives that power them, and the criteria used to select one for a task.

## Classification and comparison
- **Electrical**: DC motors, brushless DC, stepper and servo motors, solenoids, piezoelectric actuators.
- **Hydraulic**: cylinders and motors driven by pressurised fluid - very high force density.
- **Pneumatic**: air-driven cylinders and motors - fast, clean and cheap, but compressible and less precise.
- **Mechanical**: linkages, cams and gears that transmit and transform motion.

The choice depends on required force or torque, speed, precision, duty cycle, environment, energy supply and cost.

## Electric motors
- **DC brushed motor**: torque is proportional to current and speed roughly proportional to voltage; simple drive, but brushes wear.
- **Brushless DC (BLDC)**: electronic commutation gives higher efficiency and longer life.
- **Stepper motor**: moves in fixed steps; step angle = 360° / (steps per revolution). Full-step, half-step and micro-stepping modes give finer resolution. It is commonly used open-loop, but torque falls rapidly with speed and resonance can occur.
- **Servo motor**: a motor with feedback (encoder or resolver) and a controller; high precision and torque at speed.
- **AC induction motor** with a variable-frequency drive is the industrial workhorse.

## Motor drives
- An **H-bridge** allows direction reversal; **PWM** controls speed: average voltage = duty cycle × supply voltage.
- Chopper drives and four-quadrant drives allow braking and regeneration.
- Closed-loop position control compares encoder position with the set point.

## Hydraulics and pneumatics
- Components: pump or compressor, reservoir or receiver, filters, pressure-relief valve, directional control valve, flow-control valve and cylinder.
- Valve notation: a "4/3" valve has 4 ports and 3 positions; a "4/2" valve has 4 ports and 2 positions.
- Cylinder force F = p × A; extension and retraction forces differ because the rod reduces the effective area.
- Hydraulics give high force and stiffness but may leak and need maintenance; pneumatics are clean and fast but compressible, so positioning is poor.

## Selection
Match the torque-speed curve of the motor to the load, allow for inertia and duty cycle, and consider gear ratio, precision needs, available power, reliability and cost. Right-sizing avoids an oversized drive with poor efficiency.

## Quick self-check
1. **Why does a stepper motor lose torque at high speed?** At high step rates the windings cannot build current fully, so electromagnetic torque falls; resonance also hurts.
2. **What does a 4/3 directional control valve mean?** Four ports and three positions.
3. **Average voltage for a 24 V supply at 25% PWM?** 6 V.
