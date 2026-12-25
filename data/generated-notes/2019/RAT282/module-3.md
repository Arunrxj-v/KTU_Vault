# Introduction to Industrial Automation (RAT282) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module surveys the sensors and actuators used in automation, then develops pneumatic and hydraulic control circuits, including sequence design by the cascade and Karnaugh–Veitch methods. It closes with electro-pneumatic and electrohydraulic symbols, circuit design and material handling models.

## Sensors and Actuators for Automation
- A sensor converts a physical quantity into a usable signal; an actuator converts control energy into motion.
- Sensor selection considers range, accuracy, response time, output type (analog/digital), environment and cost.

## Classification of Position, Proximity and Motion Sensors
- Position sensors measure displacement or angle: potentiometers, encoders, LVDT/RVDT.
- Proximity sensors detect presence without contact: inductive (metal), capacitive (any dielectric), ultrasonic, optical and magnetic reed switches.
- Motion sensors detect speed, acceleration or rotation: tachometers, accelerometers, gyroscopes.
- Electromechanical switches (limit switches) are simple, robust contact sensors actuated by a moving machine part.
**Exam tip:** Match sensor to application: inductive for metal, capacitive for liquid/plastic, reed for magnets.

## LVDT and RVDT
- LVDT (Linear Variable Differential Transformer): a primary coil and two secondary coils with a movable core; the output amplitude and phase indicate linear displacement.
- RVDT is the rotary version, used for angular measurement such as valve position.
- Advantages: frictionless, high resolution and rugged; they need demodulation electronics.

## Electrical, Hydraulic and Pneumatic Actuators
- Electrical: solenoids, motors and servo drives are clean and precise and easy to control, but force is limited and heat can be an issue.
- Hydraulic: high force and stiffness, but needs a pump, fluid and maintenance; good for heavy loads.
- Pneumatic: fast, cheap and clean, but compressible air limits precise positioning and efficiency.

## Control Valves: Direction, Pressure and Flow
- Directional valves route flow to extend or retract actuators; they are designated by ports (P, T, A, B) and positions, e.g. a 5/2 valve.
- Pressure valves regulate or limit pressure: relief, reducing and sequence valves.
- Flow control valves set actuator speed: throttle and check valves, often in meter-in or meter-out circuits.

## Sequential Control of Single and Multiple Actuators
- Sequential control makes actuators follow a fixed step order, each step conditioned on limit switches or signals.
- For a single actuator, a reversing valve with limit switches gives extend and retract.
- For multiple actuators, write the sequence (e.g. A+ B+ A− B−) and check for conflicts; interlocks prevent opposing motions.
**Exam tip:** Convert the word sequence into limits and valve states step by step.

## Cascade Method
- The cascade method handles sequences with repeated actuator motion by grouping steps into groups separated by cascade valves.
- Procedure: list the steps, assign groups so no actuator letter repeats within one group, supply line pressure to one group at a time, and shift the group on completing its last step.
- It gives a systematic pneumatic circuit, though more valves are needed.

## Karnaugh–Veitch (KV) Map Method
- The KV method minimizes the logic that drives each actuator's valve from step signals and limit switches.
- Procedure: write a signal matrix (steps × inputs), mark 1s where an actuator must be on, group adjacent 1s, and read the simplified expression.
- It can reduce the number of valves and relays compared with cascade, but the logic must still be interlocked for safe operation.

## Electro-pneumatic/Electrohydraulic Symbols and Circuit Design
- Basic electrical elements: relay coils and contacts, solenoid coils, timers (on-delay, off-delay), pushbuttons and limit switches.
- Pneumatic–electrical converters: solenoid valves convert electrical signals into pneumatic action; pressure switches and reed switches convert back.
- Design steps: write the sequence, assign solenoids and limit switches, draw the electrical ladder and pneumatic power circuit, then add interlocks and an emergency stop.

## Quick self-check
1. Which proximity sensor works only for metal targets? The inductive proximity sensor.
2. What does an LVDT measure? Linear displacement, with direction obtained from the phase of the differential secondary.
3. When is the cascade method preferred? For sequences where an actuator letter repeats, so one group at a time can be pressurized.
