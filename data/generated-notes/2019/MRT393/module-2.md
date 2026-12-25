# Drives And Control System For Automation (MRT393) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module examines DC motor drives, still important in automation for their simple torque control. It covers motor equations, speed control by armature voltage and field flux, converter-fed drives, braking, and closed-loop DC drive design.

## DC motor fundamentals
For a separately excited DC motor:
- Back emf: E = k * phi * omega
- Torque: T = k * phi * I(a)
- Armature circuit: V = E + I(a)*R(a) + L(a)*dI(a)/dt

Key points:
- Torque is proportional to armature current, which makes DC drives naturally suited to torque control.
- Speed is roughly proportional to armature voltage and inversely proportional to flux.

## Speed control methods
- **Armature voltage control:** constant torque region below base speed; the most common method for drives.
- **Field flux control:** constant power region above base speed (field weakening).
- **Armature resistance control:** simple but lossy; used only for small, cheap drives.

Key points:
- Voltage control is done with a chopper (DC supply) or a controlled rectifier (AC supply).
- Field weakening increases speed but reduces available torque.
- Reversal requires reversing either armature or field polarity.

**Exam tip:** mark the constant-torque and constant-power regions on a torque-speed plot.

## Converter-fed DC drives
- **Single-phase controlled rectifier:** two-pulse firing; speed set by firing angle.
- **Three-phase controlled rectifier:** smoother torque, higher power.
- **DC chopper:** for battery or common DC bus systems; buck (step-down) for motoring, boost for regeneration.

Key points:
- Firing angle alpha sets the average armature voltage: V(a) = V(max) * cos(alpha) for a fully controlled rectifier.
- Discontinuous conduction at light load changes the speed relation.
- A freewheeling diode improves the power factor and smooths current.

## Braking of DC motors
- **Regenerative braking:** motor acts as generator when E > supply; energy returns to the source.
- **Dynamic (rheostatic) braking:** armature is connected to a resistor; kinetic energy dissipates as heat.
- **Plugging:** armature supply is reversed; strong braking torque but high current.

Key points:
- Regenerative braking is efficient but only possible above base speed or with a reversible converter.
- Dynamic braking is simple and reliable for emergency stops.

## Closed-loop DC drive
The speed error drives a PI controller whose output is the current reference; the current error drives the converter.

Features:
- Inner current loop provides fast torque response and overcurrent protection.
- Outer speed loop provides accurate speed regulation against load disturbances.
- Field current is controlled separately in field-weakening schemes.

Key points:
- Anti-windup is needed in the PI controller during current limiting.
- Tachogenerator or encoder feedback determines steady-state accuracy.

**Exam tip:** write the transfer function of each block (converter, armature, mechanical load) when asked to model a DC drive.

## Quick self-check
1. Write the DC motor torque equation. Answer: T = k * phi * I(a).
2. Which speed-control region lies above base speed? Answer: field-weakening, constant power.
3. Name the three DC braking methods. Answer: regenerative, dynamic and plugging.
