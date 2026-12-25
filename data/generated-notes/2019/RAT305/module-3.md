# INDUSTRIAL AUTOMATION (RAT305) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers sensors and actuators for automation, pneumatic/hydraulic control circuit design (cascade and Karnaugh-Veitch methods, step counters), and electro-pneumatic/electrohydraulic automation.

## Sensors for automation
- **Position sensors:** potentiometer, encoder (incremental/absolute), LVDT, RVDT.
- **Proximity sensors:** inductive, capacitive, magnetic, ultrasonic, photoelectric.
- **Motion sensors:** tachogenerator, accelerometer.
- **Electromechanical switches:** limit switches and micro-switches with normally open (NO) and normally closed (NC) contacts.
- **LVDT:** Linear Variable Differential Transformer - one primary and two secondary coils; the AC output amplitude and phase are proportional to core displacement; contactless and highly accurate.
- **RVDT:** the rotary version for angular displacement.

## Actuators and comparison
- **Electrical:** motors and solenoids - precise, clean, efficient.
- **Hydraulic:** cylinders and motors - very high force and stiffness, but need oil, pumps and maintenance.
- **Pneumatic:** cylinders and motors - fast, cheap, clean, but less precise and lower force.

**Exam tip:** Compare the three actuator types on force, speed, precision, cleanliness and cost.

## Pneumatic/hydraulic automation
- **Directional control valves:** designated by ports/positions - 3/2, 4/2, 5/3. A 4/2 valve has four ports and two positions.
- **Pressure and flow valves:** relief valve, pressure-reducing valve, throttle/flow-control valve.
- **Sequential control of single/multiple actuators:**
  - **Cascade method:** for sequences with conflicting signals; actuators are grouped so each is active in one group only, and group lines are pressurized in turn.
  - **Karnaugh-Veitch (KV) map method:** plot the 1/0 states of limit switches, group adjacent 1s and read simplified valve-signal equations.
  - **Step-counter systems:** a counter or timer drives the sequence step by step when cascade or KV become complex.

**Exam tip:** Practice the sequence A+ B+ A− B− with the cascade grouping - it is a frequent 9-mark item.

## Electro-pneumatic/electrohydraulic automation
Symbols used: relay coils and contacts, solenoid coils (single/double), timers (on-delay/off-delay), limit switches, pressure switches (pneumatic-electrical converters) and pushbuttons.

Circuit design: electrical relay logic drives the solenoids of directional valves, while sensors provide feedback. Hands-on models in material handling include pick-and-place, clamping, diverting and sorting systems, typically with two or three cylinders sequenced by limit switches.

Design steps:
1. Write the sequence.
2. Select actuators and valves.
3. Decide sensor feedback.
4. Design the relay logic (or apply cascade/KV).
5. Add safety interlocks (emergency stop, pressure switch).

**Exam tip:** Draw the circuit neatly with labelled solenoids (Y1, Y2) and contacts; examiners check consistency between sequence and logic.

## Quick self-check
1. What is the LVDT output? → An AC voltage whose amplitude and phase indicate core position.
2. What does "4/2 valve" mean? → Four ports, two positions.
3. When is the cascade method used? → To sequence actuators whose signals conflict.
