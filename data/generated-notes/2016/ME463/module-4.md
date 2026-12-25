# Automobile Engineering (ME463) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the ride and stopping systems - suspension, springs and brakes (including ABS) - and the electronic architecture of the modern vehicle, from ECUs and bus protocols to EV energy flow, diagnostics and ADAS.

## Suspension and springs
Requirements: support the vehicle weight, absorb road shocks, maintain wheel contact and steering geometry, and isolate the occupants from vibration. **Leaf springs** (laminated spring steel) are simple and load-bearing; **coil springs** are compact and used with dampers; independent suspension lets each wheel move separately (used for front and rear), improving ride and handling. **Air suspension** uses air springs for load levelling and variable stiffness.

## Brakes
Brakes convert kinetic energy into heat. Types: **mechanical** (cable/pedal linkage), **hydraulic** (master cylinder, wheel cylinders, brake fluid), and **air brakes** (heavy vehicles). Drum brakes use internal expanding shoes; disc brakes use a caliper pressing pads onto a rotating disc - better heat dissipation and fade resistance. The brake shoe arrangement (leading and trailing shoe) affects self-energising.

**Antilock braking system (ABS):** wheel-speed sensors detect impending wheel lock; the ECU commands a hydraulic modulator to hold, release and reapply pressure rapidly. Purpose: prevent locking so the driver retains steering control and braking distance is shortened on many surfaces. Components: wheel speed sensors, ECU, hydraulic modulator, warning lamp.

## Automotive electronics
The **ECU** (electronic control unit) is a computer that reads sensors and drives actuators. Sensors include crank/cam position, MAP/MAF, oxygen (lambda), knock, temperature, wheel speed, yaw, radar, camera and ultrasonic. Actuators include injectors, ignition coils, throttle motor, brake valves and motors.

**Electrical architecture:** distributed (many ECUs networked) versus zonal (a few powerful controllers per body zone).
**Communication protocols:**
- **CAN:** high-speed differential bus, robust, used for powertrain and chassis.
- **LIN:** low-speed, single-wire, cheap, for switches and motors.
- **Ethernet:** high bandwidth for cameras, ADAS and infotainment.

## Electric vehicles
EV components: traction battery, battery management system (BMS), inverter, electric motor, reducer/transmission, on-board and DC chargers, thermal management. Energy flow: charger/battery → inverter (DC to AC) → motor → wheels; regenerative braking returns energy from wheels → motor (as generator) → inverter → battery.

## On-board diagnostics and ADAS
**OBD basics:** the OBD-II port (DLC), diagnostic trouble codes (DTCs, e.g., P0301 = misfire in cylinder 1), freeze-frame data, readiness monitors and live PIDs. A scanner reads codes from the ECU's memory.

**ADAS basics:** sensors (radar, camera, ultrasonic, lidar), the SAE levels of automation (0-5), and functions such as LDWS (lane departure warning), lane change assist, adaptive cruise control, automatic emergency braking and driver monitoring. Autonomous vehicles combine perception, decision-making and actuation for level 3+ operation.

**Exam tip:** for ABS or ADAS questions, list components, then explain the control loop (sense → decide → actuate); for EV questions, draw the energy-flow block diagram.

## Quick self-check
1. What is the purpose of ABS? - Prevent wheel lock during braking, maintaining steering control.
2. Compare CAN and LIN. - CAN: high-speed differential, robust; LIN: low-speed single-wire, low-cost.
3. What does P0301 mean? - Misfire detected in cylinder 1.
