# Industrial Hydraulics & Pneumatics (MRT306) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Servo valves convert a small electrical or mechanical command into a precisely controlled hydraulic flow or pressure, forming the core of closed-loop fluid power control. This module covers servo valve types, feedback arrangements, electro-hydraulic and hydro-mechanical servo valves, and proportional pressure valves.

## Types of servo valves

- **Nozzle-flapper** - torque motor moves a flapper between nozzles, creating differential pressure on a spool; the spool position meters flow. Very high dynamic response, but sensitive to contamination.
- **Jet-pipe** - a jet deflects between receiver ports; robust against contamination, moderate response.
- **Deflection-plate** - similar to nozzle-flapper with a plate between nozzles.
- **Proportional valves** - solenoid-driven spool with electromagnetic force, lower cost, slower, for general control.
- **Servo valve with mechanical feedback** - spool position fed back by a spring or lever.

Single-stage valves use a torque motor directly on the spool; two-stage valves use a pilot stage (nozzle-flapper) driving a main spool.

**Past KTU question:** Describe the types of servo valves.

## Internal and external feedback

- **Internal feedback** - the valve's own spool position is fed back inside the valve (mechanical spring or LVDT), making the valve a closed-loop device in itself.
- **External feedback** - the feedback signal comes from the actuator or load (cylinder position, pressure or velocity sensor), closing the loop around the whole system.

Both matter: internal feedback linearises the valve, external feedback corrects for load disturbances and cylinder dynamics.

**Past KTU question:** Describe the internal and external feedback system.

## Electro-hydraulic servo valve

Block diagram: **electrical command -> torque motor -> flapper/nozzle pilot -> spool displacement -> metered flow -> actuator -> load**. An LVDT or spring measures spool position and feeds it back to the torque motor.

Working:

1. The command current creates magnetic torque on the armature/flapper.
2. The flapper moves between nozzles, raising pressure on one side of the spool.
3. The spool shifts, opening supply-to-actuator ports.
4. Spool movement is fed back until the torque balances.
5. Output flow is approximately `Q = Kq x - Kc pL`, proportional to spool displacement.

**Past KTU question:** Explain how an electro-hydraulic servo valve works with a block diagram; explain with a block diagram the working of an electro hydraulic servo valve.

## Hydro-mechanical servo valve

A mechanical input moves the spool through a lever; a feedback spring or mechanical linkage from the actuator returns the spool, giving closed-loop position control without electronics. It is robust and simple but has lower flexibility and needs mechanical linkage to the load.

**Comparison:** Electro-hydraulic servo valves give higher bandwidth, easier gain adjustment, remote setpoints and diagnostics, but cost more and are contamination-sensitive. Hydro-mechanical valves are simpler, cheaper and rugged, but limited to mechanical feedback and local control.

**Past KTU question:** With a sketch explain the hydro-mechanical servo valve; describe construction and operation of electro-hydraulic servo systems and compare with hydro-mechanical servo systems.

## Closed-loop electro-hydraulic servo system

Block diagram: **input -> error amplifier -> servo valve -> cylinder -> load -> output**, with a position transducer feeding back to the error amplifier. The valve dynamics are fast compared with the cylinder's hydraulic resonance. The loop gain sets stiffness and accuracy; too much gain causes oscillation.

**Past KTU question:** Draw and describe the block diagram and components of a closed-loop electro-hydraulic servo system.

## Proportional pressure valves

- **Proportional pressure relief valve** - solenoid force sets the relief pressure; it typically vents a pilot stage, so pressure rises roughly proportionally to command current. It protects/limits system pressure under electronic control and can be used for pressure profiles.
- **Proportional pressure reducing valve** - solenoid sets the downstream controlled pressure; it is normally open and closes the pilot as pressure rises, regulating outlet pressure independently of upstream changes.

Both are drawn with a solenoid on one side and a spring on the other, with the pressure signal acting on the spool.

**Past KTU question:** Explain a proportional pressure relief valve and a proportional pressure reducing valve with schematic diagrams and valve symbols.

## Quick self-check

1. Name two servo valve types.
Answer: Nozzle-flapper and jet-pipe - also deflection-plate and proportional valves.
2. What is the difference between internal and external feedback?
Answer: Internal feedback is inside the valve (spool position); external feedback comes from the actuator/load.
3. Why are servo valves contamination sensitive?

Answer: Small orifices and clearances (nozzle-flapper gaps) can be blocked by particles, causing drift or failure.
