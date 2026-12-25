# Robotics Engineering (MR302) - Module 4
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Control turns a desired motion into actuator commands. This module covers joint servo control, trajectory planning, programming methods and robot languages.

## Open-loop and closed-loop control
- Open loop: no feedback; a stepper motor system is typical. Error from load and friction is uncorrected.
- Closed loop: encoder feedback drives the error to zero. PID control is the common law:

    u = Kp e + Ki integral(e) dt + Kd de/dt

Proportional action gives fast response with offset; integral removes offset; derivative damps overshoot. Feedforward uses the known inertia and gravity terms to improve tracking.

## Robot control levels
- Joint-level servo control: each joint tracks a joint trajectory.
- Cartesian control: the path in task space is converted to joint space using the inverse Jacobian.
- Force/compliance control: controls interaction force (important in assembly and polishing).
- Impedance/admittance control: sets a relation between force and motion.

## Trajectory planning
A trajectory gives position, velocity and acceleration versus time.
- Joint-space interpolation with cubic polynomials or trapezoidal velocity profiles.
- Cartesian straight-line interpolation with inverse kinematics at each point.
- Pick-and-place uses waypoints and blend radii.

Cubic polynomial: theta(t) = a0 + a1 t + a2 t2 + a3 t3, with boundary conditions on position and velocity. For rest-to-rest motion over time T: a0 = theta0, a1 = 0, a2 = 3(thetaf - theta0)/T2, a3 = -2(thetaf - theta0)/T3.

Trapezoidal velocity profile: accelerate at a, cruise at v_max, decelerate at -a. Time = distance/v_max + v_max/a for a symmetric profile.

## Robot programming
- On-line: lead-through and teach pendant, recording poses.
- Off-line: simulation and CAD-based programming, then download.
- Languages: VAL, AML, Karel, RAPID, KRL, plus block-based and Python interfaces.
- Program constructs: move instructions (joint, linear, circular), I/O, logic, loops, subroutines.

## Simulation
Software models kinematics, dynamics, collisions and cycle time, reducing downtime. Calibration aligns the model with the real cell.

## Stability and tuning
A joint servo is stable when the closed-loop poles lie in the left half plane. Gain too high causes oscillation or instability; gain too low gives sluggish tracking. Gravity compensation, friction compensation and notch filters at the gearbox resonance improve performance. Practical tuning often starts with the manufacturer's gains, then adjusts Kp, Ki and Kd while watching step response, overshoot and settling time.

## Quick self-check
1. What does integral action remove? - Steady-state error.
2. Which interpolation gives a straight line in work space? - Cartesian interpolation.
3. What is a teach pendant? - A hand-held programming unit for on-line robot programming.
