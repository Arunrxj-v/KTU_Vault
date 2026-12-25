# Mechatronics (ME407) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Actuators convert controller commands into physical motion, force or flow. This module surveys mechanical elements (guide ways, drives, bearings and screws), hydraulic and pneumatic power with their valves and circuits, and electric motors, with attention to the torque-speed behaviour that decides which actuator fits an application.

## Mechanical actuators and basic elements
Mechanical actuators turn rotary input into linear or other motion through linkages, cams, screws, belts, chains and gears. **Guide ways** constrain the moving member to a precise path: sliding (dovetail, box) ways are stiff and well damped; rolling-element ways have low friction and no stick-slip. **Drives** transmit power: lead screws, ball screws, belt and pulley, chain, and rack and pinion.

## Bearings
- **Anti-friction (rolling) bearings:** balls or rollers between races; low starting friction, high precision, need lubrication and protection from shock.
- **Hydrodynamic bearings:** a rotating journal drags oil into a wedge, generating pressure that supports the load at speed - simple and stiff but unsuitable at low speed.
- **Hydrostatic bearings:** pressurised oil is pumped into pockets, supporting the load even at zero speed; very stiff and accurate, but needs a pump and filtration.

## Recirculating ball screws and preloading
A ball screw replaces sliding friction with balls rolling in a helical groove, the balls being recirculated through a return tube. Benefits: high efficiency (about 90%), low wear, precise positioning, long life. **Preloading** removes axial backlash: methods include oversize balls, two nuts with a spacer or tension, and offset lead. **Recirculating roller screws** use rollers instead of balls to carry much higher loads with high stiffness, common in heavy/industrial machines.

## Hydraulic and pneumatic actuators
Hydraulic and pneumatic actuators convert fluid power into linear motion (cylinders) or rotary motion (air motors, rotary actuators, vane motors). Hydraulics uses incompressible oil: high force, high pressure, stiff, needs a pump, reservoir and filtration. Pneumatics uses compressed air: clean, fast, cheap, but compressible and lower pressure, so less precise positioning.

**Valves:**
- **Directional control valves** route flow between ports (e.g., 4/2 and 4/3 way); centre configurations determine cylinder behaviour.
- **Pressure control valves** limit or regulate pressure: relief valve, pressure-reducing valve, sequence valve, counterbalance valve.
- **Process control valves** modulate flow in a process loop: globe, diaphragm, butterfly, ball valves with pneumatic or electric actuators.

Standard ISO symbols are used in circuit diagrams. A typical hydraulic circuit comprises a pump, relief valve, filter, directional valve and double-acting cylinder; the same circuit with a compressor and air service unit forms a pneumatic circuit.

## Rotary actuators and electric motors
Rotary actuators include rack-and-pinion cylinders, vane actuators and rotary motors. Electric motors:
- **DC motor:** simple speed control; back-emf E = kΦω and torque T = kΦI give a nearly linear torque-speed curve.
- **AC induction motor:** rugged constant-speed drive; needs a VFD for speed control.
- **BLDC motor:** electronically commutated permanent-magnet motor, high efficiency and power density.
- **Stepper motor:** moves in fixed steps (e.g., 1.8°), position controlled by counting pulses, excellent for open-loop positioning; torque falls with speed.

**Exam tip:** compare actuators in a table (force, speed, accuracy, cost, stiffness) - a favourite part-A/part-B question.

## Quick self-check
1. What does preloading a ball screw remove? - Axial backlash, increasing stiffness and positioning accuracy.
2. Which bearing supports a load at zero speed? - Hydrostatic bearing (oil supplied under pressure).
3. Why does a stepper motor lose torque at high speed? - Coil inductance limits current rise, so fewer steps can be followed without losing synchronism.
