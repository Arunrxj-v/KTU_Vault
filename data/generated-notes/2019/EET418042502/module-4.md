# ELECTRIC AND HYBRID VEHICLES (EET418042502) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The final module looks at how an EV is validated and integrated, how its ECUs communicate over CAN and how Vector tools support simulation and calibration. It also covers vehicle sensors, hardware/software interfaces, implementation challenges, and chassis design with battery positioning.

## Vehicle validation and system integration
- Validation is done in layers: component tests, hardware-in-the-loop (HIL), then vehicle-level durability and safety testing.
- System integration means making the powertrain, thermal system, controls and communications work together in one vehicle.
- The V-model links requirements to design, implementation and verification at each level.
- Integration follows an order: powertrain and battery, then thermal and electrical systems, then network and software, and finally full-vehicle tests on the road or a dynamometer.

## CAN networking and Vector tools
- **CAN** is a multi-master serial bus on a differential pair, arbitrated by message identifier, with classic CAN carrying 8 data bytes per frame at up to 1 Mbit/s.
- Higher-layer protocols such as J1939 and CANopen define message meanings.
- **Vector tools** (CANalyzer, CANoe, CANape) monitor, simulate and calibrate ECU networks, and support HIL testing.

## EV sensors and ECU interfacing
- Sensors include battery temperature and voltage, motor position (resolver/encoder), accelerator and brake pedal, current, isolation monitoring and state-of-charge estimation.
- ECUs read them through ADCs and digital inputs and exchange them with the vehicle controller over CAN.
- Shielding, grounding and filtering protect low-level signals from switching noise.

## Hardware/software interfaces and implementation challenges
- Interfaces span sensor conditioning, ADC inputs, gate drivers and communication buses.
- Common challenges: EMC/EMI noise, real-time deadlines, functional safety, calibration and fault diagnostics (DTCs).
- Typical examples: filtering a noisy current measurement, torque derating on over-temperature and correcting SOC estimation errors.

## Chassis design and battery positioning
- The chassis must carry battery mass, protect it in a crash and give a low centre of gravity.
- A floor-mounted "skateboard" layout improves stability and frees passenger space.
- Design considerations: weight distribution, ground clearance, cooling paths, torsional stiffness and serviceability.
- Battery positioning also affects crashworthiness: the pack is usually protected by a dedicated cage between the axles, away from the crumple zones.

## Quick self-check
1. What is the main advantage of CAN in a vehicle? - Reliable multi-master communication with arbitration and few wires.
2. Why is a floor-mounted battery pack preferred? - It lowers the centre of gravity and improves stability and space.
3. What does HIL testing validate? - Control software and ECUs against a simulated plant before vehicle-level tests.
