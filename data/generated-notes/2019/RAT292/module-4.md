# Sensors And Actuators For Robots (RAT292) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the actuators that move robots: electric motors and their drives, hydraulic and pneumatic systems, and newer smart materials. Actuator selection balances force, speed, precision, and cost.

## Electric motors
- DC brushed motor: simple drive, brushes wear; torque T = K_t I_a and back-emf E_b = K_e ω.
- BLDC/PMSM: electronic commutation, high efficiency, high power density; used in industrial robots.
- Stepper motor: discrete steps, open-loop positioning, holding torque.
- Servo motor: closed-loop control with encoder feedback.
- AC induction motor: robust and cheap, mainly for factory equipment rather than precise robot joints.

**Exam tip:** For a given motor, K_t (N·m/A) equals K_e (V·s/rad) in SI units - useful for checking datasheets.

## Motor drives and control
- H-bridge for DC direction and PWM speed control.
- PWM duty cycle sets the average voltage: V_avg = D · V_supply.
- Current control loop produces torque (torque ∝ current); velocity and position loops are cascaded above it.
- Field-oriented control (FOC) for BLDC/PMSM gives smooth torque with Clarke-Park transforms.
- Regeneration returns energy to the supply when braking; braking choppers dissipate it otherwise.

**Exam tip:** A servo drive's three loops are current (fastest), velocity, then position (slowest) - the cascade structure.

## Hydraulic actuators
Hydraulic systems use pressurised oil to produce large forces.

- Components: pump, reservoir, valves (servo/proportional), cylinders and motors, filters.
- Force F = p A; speed depends on flow Q = A v.
- Advantages: high force density, stiffness, precise fast response, heavy payloads.
- Disadvantages: oil leaks, maintenance, noise, and the need for a power unit.
- Applications: excavators, off-road machines, heavy robot arms.

**Exam tip:** Hydraulic stiffness makes them good for force-controlled tasks but dangerous in collaborative settings.

## Pneumatic actuators
Pneumatic systems use compressed air.

- Components: compressor, filter-regulator-lubricator, solenoid valves, cylinders, and grippers.
- Advantages: fast, cheap, clean, compliant, and safe (air is compressible).
- Disadvantages: poor position control, low efficiency, and noise.
- Applications: pick-and-place, grippers, packaging, and soft robotics.

**Exam tip:** Air compressibility makes pneumatics ideal for simple end-to-end motion but poor for intermediate positioning.

## Smart and emerging actuators
- Piezoelectric actuators: precise, fast, high force but small stroke; used in micro-positioning and vibration damping.
- Shape-memory alloys: change shape on heating; slow but compact.
- Electroactive polymers and artificial muscles: compliant, large strain.
- Series elastic actuators: a spring between motor and load for force sensing and safety in collaborative robots.
- Magnetic levitation and direct-drive linear motors: zero friction, high precision.

**Exam tip:** Series elasticity trades bandwidth for safety and force fidelity - the reason collaborative robots use it.

## Actuator selection
- Determine load torque, speed, duty cycle, and acceleration requirements.
- Match the power source available (electric, hydraulic, pneumatic).
- Consider precision, back-drivability, size, weight, cost, and maintenance.
- Size the motor with a margin for transients and check thermal limits.

**Exam tip:** Use the RMS torque over a duty cycle, not the peak torque, to check motor heating.

## Quick self-check
1. Write the force of a hydraulic cylinder. - F = p A.
2. Why is pneumatic positioning imprecise? - Air is compressible, so position depends on load and pressure.
3. What is the advantage of a series elastic actuator? - It provides force sensing and safety through intentional compliance.
