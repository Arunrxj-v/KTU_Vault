# Fundamentals of Instrument Technology (MNRUT309) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers actuators - devices that convert control signals into physical motion: their classification into electric, hydraulic and pneumatic types, their advantages and disadvantages, ideal characteristics, and the construction and working of stepper, DC, DC servo, AC and linear actuators, plus hydraulic and pneumatic circuits.

## Classification and ideal characteristics
Classified by energy source: **electric** (motors), **hydraulic** (pressurised oil) and **pneumatic** (compressed air). Ideal actuator characteristics: high power-to-weight ratio, fast response, precise controllability, high stiffness, reliability, low cost and easy interface with controllers.

## Electric actuators
- **Stepper motor:** rotates one discrete step per pulse; no feedback needed for many uses; position control by counting pulses; full step, half step or microstepping. Used in printers, CNC and robotics.
- **DC motor:** continuous rotation from a DC supply; speed set by voltage, direction by polarity; simple but needs feedback for position.
- **DC servo motor:** a DC motor with encoder feedback and a servo controller for closed-loop position/speed control; low inertia, high precision.
- **AC motors:** induction or synchronous (PMSM/BLDC) machines; rugged, efficient, brushless, used in industrial robots.
- **Linear actuators:** convert rotary to linear motion - screw-driven, belt or voice-coil (solenoid) types for push-pull strokes.

**Exam tip:** "stepper motor vs servo motor" - open-loop discrete positioning versus closed-loop high-accuracy control.

## Hydraulic actuators
Hydraulic actuators use pressurised oil through a pump, reservoir, filter, valves and cylinders.
- **Typical circuit:** pump → pressure relief valve → directional control valve → double-acting cylinder → return to tank.
- **Components:** hydraulic pump, tank, filters, control valves (direction, flow, pressure), cylinder/motor, accumulators.
- **Advantages:** very high force/torque density, precise, stiff, good for heavy loads, self-lubricating.
- **Disadvantages:** oil leaks, maintenance, pump infrastructure, slower response, heavy, pollution risk, fire hazard with flammable fluid.

## Pneumatic actuators
Pneumatic actuators use compressed air: compressor, filter-regulator-lubricator (FRL), directional valves and cylinders.
- **Typical circuit:** compressor → FRL unit → 5/2 solenoid valve → double-acting cylinder → exhaust.
- **Advantages:** clean, cheap medium, fast, simple, safe in explosive environments, low maintenance cost.
- **Disadvantages:** compressibility gives less precise positioning, lower force than hydraulics, noisy, air preparation needed, energy inefficiency.

**Exam tip:** compare the three actuator families in a table: medium, force, precision, cost and maintenance.

## Quick self-check
1. Why is a stepper motor called a digital actuator? Its rotation is a fixed increment per input pulse.
2. Give one advantage and one disadvantage of pneumatics. Advantage: fast and clean; disadvantage: compressible air limits precision.
3. What does a servo motor add over a plain DC motor? Closed-loop feedback (encoder) with a controller for precise position/speed.
