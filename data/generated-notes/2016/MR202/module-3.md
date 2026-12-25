# Sensors And Actuators(Mc) (MR202) - Module 3
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Actuators convert fluid power into motion. This module covers cylinders and motors, speed control, fail-safe actuators, stepper motors and tachogenerators, and signal conversion.

## Cylinders and their force
For a double-acting cylinder:
- Extension force F = p A.
- Retraction force F = p (A - a).
- Speed v = Q/A, where Q is the flow.
Cushioning at the stroke ends is achieved by trapping oil and releasing it through a needle valve. A typical cylinder has barrel, piston, rod, end caps, seals, ports, cushion collar and needle valve.

**Past KTU question:** With a neat diagram explain the construction details of a typical cylinder.

## Hydraulic motors and speed control
Motors convert fluid power into rotary motion. A radial piston motor gives the highest torque at low speed because of its large displacement per revolution. Gear motors are cheap and fast, vane motors are balanced, and axial piston motors are efficient at high pressure.

Meter-out speed control places the throttle at the outlet of the actuator. The actuator is fed with full pump flow but exhaust is restricted, so the cylinder moves smoothly even with a resistive load, although energy is wasted as heat and the circuit can be stiff under overrunning loads.

**Past KTU question:** Which motor gives the highest torque? Explain with a diagram; demonstrate meter-out speed control.

## Fail-safe actuators
- Fail-up (fail to open) actuator: on loss of signal, spring or stored pressure drives the valve to the open position.
- Fail-down (fail to close) actuator: on loss of signal, the valve closes.

The terms describe the position taken when energy fails: "fail up" means a valve goes to the open/full-flow position, "fail down" means it closes. A fail-up actuator is so termed because its spring returns the stem upwards to open the valve. The choice depends on the safe condition of the process, for example cooling water valves often fail open.

**Past KTU question:** Explain the working of fail-down actuators; explain why a fail-up actuator is so termed; discuss the working of fail-up and fail-down actuators.

## Stepper motors
A stepper motor rotates in discrete steps when its windings are switched in sequence. Types: variable reluctance, permanent magnet and hybrid. Step angle = 360/(number of steps per revolution), e.g. 1.8 degrees for 200 steps. In NC systems they provide open-loop positioning, feed, and indexing. Applications: printers, plotters, CNC drives, robotics.

**Past KTU question:** Explain the working of the stepper motor in a numerical control system; brief out the applications of a stepping motor.

## Tachogenerators
A tachogenerator is a small generator whose output voltage is proportional to speed, used for speed feedback in closed-loop control. An AC tachogenerator gives amplitude and frequency proportional to speed; a DC tachogenerator gives a DC voltage with polarity indicating direction.

**Past KTU question:** Demonstrate the working of tachogenerators; explain tachogenerators.

## Signal conversion
An I-P converter turns a 4-20 mA electrical signal into a 3-15 psi pneumatic signal (or 0.2-1 bar) for a valve positioner. A coil moves a flapper against a nozzle, changing back pressure, which a relay amplifies. The reverse (P-I) converter does the opposite.

**Past KTU question:** With a neat sketch discuss the working of an I-P converter.

## Proportional pneumatics
A proportional valve continuously varies flow or pressure in proportion to the electrical command, allowing smooth positioning instead of on-off control. It is used in soft-start, positioning and force control.

**Past KTU question:** Explain proportional pneumatic control.

## Quick self-check
1. Why does a radial piston motor deliver high torque? - It has a large displacement at low speed.
2. What is a fail-open actuator? - One that opens the valve when energy is lost.
3. What is the step angle of a 200-step stepper motor? - 1.8 degrees.
