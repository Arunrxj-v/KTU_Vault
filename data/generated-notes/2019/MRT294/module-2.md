# Industrial Automation (MRT294) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Every automated system needs to sense its state and act on the world. This module covers industrial sensors, actuators and electric drives, together with the switching and protection devices that connect them to controllers.

## Sensors in industrial automation

**Discrete (on/off) sensors**

- **Limit switch** - mechanical contact, rugged and simple.
- **Inductive proximity sensor** - detects metal targets, no contact.
- **Capacitive proximity sensor** - detects almost any material, including liquids.
- **Photoelectric sensor** - through-beam, retro-reflective or diffuse, for presence and counting.
- **Reed and Hall sensors** - magnetic detection.

**Analog and position sensors**

- **Linear and rotary encoders** - incremental (`A`, `B`, `Z` channels) or absolute; give position and velocity.
- **Resolvers, LVDT** - robust analog position feedback.
- **Strain gauges, load cells** - force measurement.
- **Pressure, temperature, flow transmitters** - 4-20 mA current loops are standard because current is immune to voltage drop.

**Exam tip:** Know why 4-20 mA is preferred: the live zero at 4 mA shows a broken wire as 0 mA.

## Actuators

- **Electric motors** - induction (workhorse), DC brushed/brushless, stepper, servo.
- **Pneumatic cylinders** - fast, cheap, limited force and positioning.
- **Hydraulic cylinders and motors** - high force and stiffness.
- **Solenoids and valves** - directional, proportional and servo valves.
- **Robots and linear stages.**

Key comparison: pneumatic is clean and fast but hard to position; hydraulic gives high power density but needs a power unit and suffers leaks; electric gives the best controllability and efficiency.

## Electric drives and power switching

A drive is the power electronics plus controller that regulates a motor. Common types:

- **Contactors and motor starters** - direct-on-line, star-delta, soft starters.
- **Variable frequency drive (VFD)** - rectifier, DC link, inverter with PWM; controls induction motor speed by `f` and `V/f` ratio.
- **Servo drive** - closed-loop torque, velocity or position control with encoder feedback.
- **Stepper drive** - open-loop position by counting pulses.

**Relay and contactor operation:** a coil produces a magnetic field that closes contacts. A relay switches small loads; a contactor switches motor current. Freewheeling diodes suppress the coil's turn-off voltage spike.

## Wiring, protection and safety

- **Protection devices** - fuses, miniature circuit breakers, overload relays, earth-leakage devices.
- **Signal standards** - 24 V DC binary, 4-20 mA analog, 0-10 V analog.
- **Isolation** - optocouplers separate field wiring from controllers.
- **Sourcing versus sinking** I/O is a common wiring pitfall.

## Quick self-check

1. Why is 4-20 mA used for industrial analog signals?
Answer: It is robust over long cables and the 4 mA live zero detects a broken wire.
2. What does an incremental encoder provide?
Answer: Pulse trains A and B for position and direction (plus Z index), from which speed is derived.
3. Name two differences between pneumatic and hydraulic actuators.
Answer: Pneumatic is fast and cheap but low force and poor positioning; hydraulic gives high force/stiffness but needs a power unit and can leak.
