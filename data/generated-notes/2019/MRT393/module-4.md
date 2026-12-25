# Drives And Control System For Automation (MRT393) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module connects drives to the wider control system of an automated plant: sensors, programmable controllers, industrial networks and the safety functions that surround a drive. It also surveys typical industrial applications and the process of selecting a drive.

## Sensors and feedback devices
Drives and automation systems depend on measurement:
- **Encoders** (incremental and absolute) measure speed and position.
- **Resolvers** are robust rotary transformers used in harsh environments.
- **Tachogenerators** give an analog speed voltage.
- **Current and voltage sensors** (Hall, shunt, CT) feed the control loops.
- **Proximity, photoelectric and limit switches** detect presence and position.
- **Temperature and vibration sensors** support condition monitoring.

Key points:
- Resolution and accuracy of the sensor bound the achievable control quality.
- Digital feedback is preferred for noise immunity.
- Redundant sensors are used where safety depends on measurement.

## Programmable controllers and drive integration
A PLC or industrial PC supervises drives over fieldbus networks.
- The controller issues speed/torque references and start/stop commands.
- Drives report status, faults, energy consumption and process values.
- Motion controllers coordinate multiple axes for robotics and CNC.

Key points:
- Cyclic data exchange carries references and status; acyclic services handle configuration.
- Deterministic networks matter for synchronized motion.
- Drive parameters are often stored centrally for fast replacement.

## Industrial communication networks
- **Profibus / Profinet, EtherCAT, EtherNet/IP, Modbus TCP, CANopen:** fieldbus and industrial Ethernet options.
- **Ethernet-based protocols** dominate new installations because of bandwidth and integration with IT systems.

Key points:
- Latency, jitter and determinism differ between protocols.
- Cybersecurity segmentation is increasingly important once drives join the plant network.

## Safety and protection
- **Protective functions:** overcurrent, overvoltage, earth fault, overtemperature, stall detection.
- **Safe torque off (STO):** removes torque without removing power, enabling safe maintenance.
- **Emergency stop:** categorized by ISO 13850 stop classes; the drive must follow a defined stopping category.
- **Enclosures and cooling:** IP ratings, derating at altitude and temperature.

Key points:
- Safety functions are certified separately from ordinary control.
- Braking resistors must be thermally protected.

**Exam tip:** distinguish STO (no torque) from safe stop 1 (controlled stop then STO) and safe stop 2 (safe operational stop).

## Applications and drive selection
Typical applications: conveyors, pumps and fans (energy saving), compressors, mixers, extruders, machine-tool spindles and axes, hoists and cranes, packaging and textile lines, and robotics.

Selection checklist:
- Load torque-speed profile and duty cycle.
- Required speed range, accuracy and overload.
- Supply voltage, harmonics and regeneration needs.
- Environment (temperature, dust, altitude), enclosure and cooling.
- Communication protocol, safety level and maintenance access.

Key points:
- Oversizing wastes energy and money; undersizing causes thermal trips.
- Energy savings in quadratic loads arise because power falls with the cube of speed.
- Life-cycle cost, not purchase price, should guide selection.

## Quick self-check
1. Name two position feedback devices. Answer: encoder and resolver.
2. What does STO remove? Answer: torque-producing power from the motor, without removing the supply.
3. Why do variable-speed fan drives save energy? Answer: power varies approximately with the cube of speed.
