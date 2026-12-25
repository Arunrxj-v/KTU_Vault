# Sensors And Actuators(Mc) (MR202) - Module 5
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module looks at the control side: how controllers process error signals, how proportional and integral action are combined, and how actuators are applied in numerical control and process applications.

## The control loop
A closed loop compares the measured variable with the setpoint, forms the error e = setpoint - measurement, and the controller computes a manipulated output for a valve or other actuator. Components: sensor, controller, actuator, process and feedback path.

## Two-term and three-term controllers
- Two-term (PI) controller: output = Kp e + Ki integral(e) dt. Proportional action responds to the present error, and integral action removes steady-state offset.
- Three-term (PID) controller: output = Kp e + Ki integral(e) dt + Kd de/dt. Derivative action anticipates the trend and damps overshoot.

Tuning sets Kp, Ti and Td. Rules of thumb (Ziegler-Nichols) use the ultimate gain and period. Integral windup and derivative noise are practical problems; anti-windup and filtered derivative help.

**Past KTU question:** Explain 2-term and 3-term controllers; compare the working of all types of controllers.

## Proportional pneumatic control
A proportional controller gives an output that changes continuously with error. In a pneumatic system the flapper-nozzle, relay and feedback bellows produce a proportional pressure. Proportional-only control leaves an offset; adding integral action (a PI action unit) removes it.

**Past KTU question:** Explain proportional pneumatic control.

## Stepper motor in NC systems
In open-loop NC, the controller sends a pulse train: each pulse advances the stepper by one step. Feed rate is set by the pulse frequency, and position by the number of pulses. A leadscrew converts rotation into table movement: distance = steps x pitch/(steps per revolution). Closed-loop systems use encoders instead.

**Past KTU question:** Explain the working of a stepper motor in a numerical control system; investigate the working of a stepping motor in an NC system.

## Applications
- Valve positioners and fail-safe valve actuators.
- Hydraulic presses, injection moulding machines, lifts and excavators.
- Pneumatic pick-and-place, packaging and clamping.
- Robotics end effectors and mobile actuators.
- Process control: flow, level, pressure and temperature loops.

## Safety and maintenance
Regular filter cleaning, oil-level checks, seal inspection and pressure checks prevent failures. Fail-safe direction should be chosen so that a loss of power is safe for the process. Lockout/tagout is essential before maintenance.

## Quick self-check
1. What does integral action remove? - Steady-state offset.
2. What does derivative action do? - Predicts the error trend and damps overshoot.
3. How is table position set in open-loop NC? - By counting pulses sent to the stepper motor.
