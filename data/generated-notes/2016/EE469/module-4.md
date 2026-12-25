# Electric and Hybrid Vehicles (EE469) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers how an EV is validated and integrated as a complete system: controller area networking and simulation tools, the sensors and ECUs on the vehicle network, hardware/software interfaces, and the chassis and battery packaging decisions that shape the vehicle.

## Vehicle validation and system integration
Validation demonstrates that the integrated vehicle meets its requirements before and during production. Typical stages:
- **Component level:** battery, motor, inverter and charger tested to their specifications.
- **System level:** powertrain, thermal and electrical systems integrated on test benches (HIL - hardware in the loop).
- **Vehicle level:** durability, crash, EMC, charging interoperability, climate and NVH tests.

Functional safety (ISO 26262) assigns ASIL levels to hazards; requirements traceability ties each test to a requirement. System integration coordinates mechanical, electrical, thermal and software interfaces across suppliers.

## Controller Area Network (CAN)
CAN is a differential, multi-master serial bus designed for robust automotive communication:
- Nodes exchange **frames** with an 11-bit (standard) or 29-bit (extended) identifier; the identifier also gives priority through bit-wise arbitration.
- Data is up to 8 bytes in classic CAN (64 in CAN-FD), with CRC and acknowledge fields for error detection.
- ECUs broadcast signals (speed, temperature, voltage, torque) at defined rates; a **DBC** file documents message layouts.
Other automotive buses include LIN (low-cost body functions) and FlexRay/Ethernet for high-speed needs.

## Vector tools simulation
Vector tools model and analyse the network: **CANoe** simulates the whole network and remaining bus traffic, **CANalyzer** monitors and filters live traffic, **CANape** calibrates ECUs via measurement and calibration protocols (XCP). Simulation lets engineers test ECU behaviour, timing and fault scenarios before hardware exists, and replay recorded traces for diagnosis.

## EV sensors and ECUs
EV-specific sensors feed the electronic control units:
- Battery: cell voltage taps, temperature thermistors, pack current (shunt/Hall), insulation monitoring.
- Powertrain: rotor position (resolver/encoder), motor temperature, phase currents, DC-link voltage.
- Vehicle: brake-pedal position, accelerator, steering angle, wheel speed, collision and gas sensors.
- Charging: connection proximity pilot, control pilot, inlet temperature.

ECUs: VCU (vehicle control), BMS (battery management), MCU (motor control), charger, DC-DC, and body/thermal controllers, all exchanging data on the vehicle network.

## Hardware and software interfaces; implementation challenges
Hardware interfaces include sensors, actuators, gate drivers, ADCs and transceivers; software includes real-time control loops, state machines and diagnostics (UDS/OBD). Implementation challenges: hard real-time deadlines, safety and redundancy, EMC in a high-current environment, calibration and versioning, security, and cost/weight constraints. Examples solved in practice: torque derating when the battery limits power, thermal protection strategies, limp-home modes and over-the-air updates.

## Chassis design and battery positioning
The chassis is the structural and packaging foundation. Battery placement options - floor (skateboard), tunnel, rear - affect:
- **Dynamics:** a low, central mass lowers the centre of gravity, reducing roll and improving handling.
- **Weight distribution:** balanced front/rear placement improves traction and stability.
- **Crash safety:** the pack must sit inside the protected deformation zone, with a robust enclosure and disconnect strategy.
- **Packaging:** ground clearance, occupant space, cooling routing and serviceability.

Design work uses CAD, structural analysis (FEA) and crash simulation, and must balance stiffness, weight and cost.

**Exam tip:** For "implementation challenges", pick a concrete example (e.g., battery over-temperature) and describe sensor → ECU decision → actuator path.

## Quick self-check
1. What is CAN arbitration? - Priority-based contention where the dominant identifier wins without data loss.
2. What does a BMS do? - Monitors cells, estimates SOC/SOH, balances, and protects the pack.
3. Why place the battery low and central? - It lowers the centre of gravity, improves balance and keeps the pack within the crash-protected zone.
