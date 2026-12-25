# Robotics And Automation (221TME007) - Module 3
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
A robot becomes useful only when it can sense, actuate and regulate its motion. This module surveys the sensors and actuators used in robotics and the control strategies - from PID feedback to computed-torque control - that turn a kinematic mechanism into a precise machine.

## Robot sensors
Sensors are internal (proprioceptive) or external (exteroceptive).

- Internal: encoders (incremental and absolute), resolvers, tachometers, potentiometers, limit switches.
- External: force/torque sensors, tactile pads, proximity sensors, vision cameras, laser range finders, LIDAR.

An incremental encoder measures relative motion by counting pulses; resolution depends on pulses per revolution and any quadrature decoding. An absolute encoder reports the shaft angle directly, so it needs no homing.

**Exam tip:** Quadrature decoding of two encoder channels gives both position and direction, and multiplies resolution by four.

## Actuators and drives
Actuators convert energy into joint motion.

- Electric: stepper motors (open-loop discrete steps), DC/AC servo motors (closed-loop), brushless drives.
- Hydraulic: high force-to-size ratio, but need pumps, valves and maintenance.
- Pneumatic: fast and cheap for pick-and-place, but low stiffness and poor position control.

Gearboxes, belts and harmonic drives match motor speed and torque to the joint. Backlash and compliance are key selection issues.

**Exam tip:** Steppers are open-loop and can lose steps under overload; servos close the loop with feedback, which is why they dominate industrial arms.

## Feedback control and PID
A standard joint controller compares the commanded and measured value:

`e(t) = r(t) - y(t)`

`u(t) = Kp e + Ki ∫e dt + Kd de/dt`

- Proportional term: responds to present error.
- Integral term: removes steady-state offset, but can cause windup.
- Derivative term: damps overshoot, but amplifies noise.

Practical additions: anti-windup clamping, derivative filtering, feedforward from the planned trajectory and gravity compensation.

**Exam tip:** Increasing `Kp` usually reduces steady error but can destabilise; adding `Kd` adds damping. Explain each effect separately.

## Advanced control strategies
- Computed-torque (inverse dynamics) control: cancel nonlinear dynamics with the model, then apply linear PID to the error.
- Impedance/admittance control: regulate the dynamic relationship between force and motion for contact tasks.
- Adaptive and robust control: handle payload or parameter uncertainty.
- Force control: direct force sensing for grinding, assembly and polishing.

**Exam tip:** For free motion, position control is enough; when the robot touches the environment, force or impedance control is required.

## Quick self-check
1. What is the difference between incremental and absolute encoders? Incremental counts pulses from a reference; absolute reports the angle directly.
2. Which PID term removes steady-state error? The integral term.
3. When is force control preferred over position control? When the robot interacts with a constrained environment.

