# Electric and Hybrid Vehicles (EE469) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Charging connects EVs to the grid, and the battery pack with its management electronics is the most safety-critical part of the vehicle. This module covers charging infrastructure and protocols, battery pack engineering, sensors and safety standards, power electronics, and thermal management.

## Charging infrastructure and technology
- **AC charger (onboard):** AC is supplied and converted by the vehicle's onboard charger; slow charging at home or work, single or three phase.
- **DC fast charger:** conversion is off-board, bypassing the onboard charger; high power for rapid charging.
- **Wireless charging:** inductive transfer, convenient but lower efficiency and sensitive to alignment.
- **Battery swapping:** exchanging a discharged pack for a charged one; fast "refuelling" but needs standardisation and inventory.

Charging is often classed by power level (for example 3.3-22 kW AC and 50-350 kW DC).

## Charging protocols
- **CHAdeMO:** early Japanese DC standard using CAN.
- **CCS2:** Combined Charging System (AC and DC in one connector), the European/US standard using power-line communication.
- **GB/T:** Chinese standard.
- **Customised protocols:** manufacturer-specific.

Protocol functions: handshake, insulation check, power negotiation, charging control and fault handling.

## Battery box, busbar and pack design; sensors and safety
- **Battery box engineering:** mechanical enclosure (crash protection, IP sealing, vibration), cell holders and cooling plates.
- **Busbar design:** cross-section from current and allowable temperature rise; copper or aluminium; weld and joint quality matter.
- **Pack design:** series/parallel (S/P) arrangement to meet voltage and capacity, module structure, and cell compression.
- **Sensors:** cell voltage, pack and charge temperature (NTC thermistors), current (shunt or Hall), insulation resistance, collision and gas sensors.
- **Safety standards:** IEC 62660, UN 38.3 (transport), Indian standards such as IS 16893 and IS 18294, and thermal-propagation requirements.

Power electronics: onboard charger (AC-DC), DC-DC converter, inverter, and the controller managing them.

## Thermal management of power electronics and batteries
Heat sources: switching and conduction losses in semiconductors, and ohmic and entropic heat in cells. Cooling: air, liquid (water-glycol), refrigerant direct cooling, and cold plates. Goals: keep junction and cell temperatures within limits, reduce temperature gradients (which cause cell imbalance), and preheat in cold climates. The system includes pumps, radiators, fans, valves and the thermal controller.

## Vehicle validation and system integration
Validation proves the vehicle meets requirements: durability, EMC, crash, charging interoperability, climate tests and functional safety (ISO 26262). System integration combines powertrain, thermal, electrical and software systems.

## CAN bus and Vector tools
**Controller Area Network (CAN):** a differential, multi-master serial bus with message-based priority arbitration; ECUs exchange frames with IDs carrying signals. Common protocols include CAN classic, CAN-FD and LIN. **Vector tools** (CANoe, CANalyzer, CANape) simulate, analyse and calibrate bus traffic. Simulation validates ECU behaviour and network timing before physical builds.

## EV sensors, ECUs, chassis design and battery positioning
EV-specific sensors: SOC/SOH estimation, motor position and temperature, inverter current, brake-pedal travel, charging-interface sensors - all interfaced to ECUs (VCU, BMS, MCU, charger). Implementation challenges: real-time constraints, functional safety, EMC and calibration.

**Chassis design** must accommodate the battery's mass (often the largest single component); low, central placement (the skateboard layout) lowers the centre of gravity and improves handling, while crash structure protects the pack.

**Exam tip:** Link battery positioning to both dynamics (low centre of gravity) and crash safety (protected zone).

## Quick self-check
1. Difference between AC and DC charging? - AC uses the onboard charger; DC fast charging converts off-board and feeds the battery directly.
2. What is a busbar in a pack? - A conductor distributing current between cells and modules.
3. Why are thermal gradients harmful? - They cause uneven ageing and state-of-charge imbalance across cells.
