# Autotronics (MR407) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Autotronics is the application of electronics, sensors and embedded control to automobiles. This module introduces the electronic architecture of a modern vehicle and the sensors that feed the engine and safety controllers, with emphasis on throttle position, manifold pressure and tyre pressure sensing.

## Automotive electronics architecture

A modern vehicle contains dozens of electronic control units (ECUs) connected by in-vehicle networks.

- **Sensors** convert physical quantities (pressure, temperature, position, speed) into electrical signals.
- **ECUs** process sensor data and compute actuator commands.
- **Actuators** convert commands into physical action: injectors, ignition coils, motors, valves.
- **Networks** such as CAN, LIN and FlexRay exchange data between ECUs.

The engine control unit (ECU) is the central example: it balances fuel, air and spark in a closed loop using oxygen-sensor feedback.

## Throttle position sensor (TPS)

The TPS measures the angle of the throttle plate, which tells the ECU how much air the driver is demanding.

- Most common type: a potentiometer (a three-terminal resistive divider) whose wiper moves with the throttle shaft.
- The ECU supplies a reference voltage, typically 5 V, and reads the returned signal, typically 0.5-4.5 V from closed to wide-open throttle.
- Contactless (Hall-effect or inductive) types avoid wear from sliding contacts.
- Uses: fuel injection quantity, ignition timing, automatic-gearbox shift points, electronic throttle control.
- **Fault effect:** a faulty TPS can cause hesitation, idle instability or limp-home mode.

**Past KTU question:** Discuss the working of the throttle position sensor.

## Manifold absolute pressure (MAP) sensor

The MAP sensor measures pressure in the intake manifold, from which the ECU infers engine load and, with temperature, air mass.

- **Capacitive type:** a silicon diaphragm deflects with pressure and changes capacitance; an ASIC converts this to a voltage.
- **Piezoresistive type:** resistance changes with diaphragm strain.
- Output is proportional to absolute pressure; low voltage at idle vacuum, higher at wide-open throttle.
- Uses: fuel calculation (speed-density method), boost control in turbocharged engines, fault detection.

**Past KTU question:** Write a note on the manifold pressure sensor.

## Tyre pressure monitoring system (TPMS)

TPMS warns the driver about under-inflation, which increases rolling resistance, tyre wear and the risk of blow-outs.

- **Indirect TPMS:** reuses ABS wheel-speed sensors; a deflating tyre rolls with a smaller radius, so it spins faster. Cheap but less accurate and slow to respond.
- **Direct TPMS:** each wheel has a pressure sensor, transmitter and battery; data are sent by RF to the receiver and displayed per wheel. Accurate and fast, but costlier and needs battery/sensor servicing.
- Regulations in many countries require TPMS on new vehicles.

**Past KTU question:** What is TPMS? Explain briefly.

## Other common sensors

- Crank and camshaft position (Hall/inductive) for speed and timing.
- Mass air flow (hot-wire) sensor for air quantity.
- Oxygen (lambda) sensor for air-fuel ratio feedback.
- Knock sensor (piezoelectric) to retard ignition.
- Wheel-speed sensors for ABS and traction control.

## Quick self-check

1. **What does the TPS measure?** The throttle plate angle, indicating driver air demand.
2. **Why does the MAP sensor matter for fuel injection?** It estimates engine load, which determines the injected fuel mass.
3. **Direct vs indirect TPMS?** Direct uses pressure sensors in each wheel; indirect infers pressure from wheel speeds.
