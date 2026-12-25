# AUTOMOBILE ENGINEERING (MET352) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the chassis systems that keep the vehicle comfortable and controllable - suspension, springs and brakes - and the electronics that now manage them, including ECUs, buses, electric-vehicle components, diagnostics and ADAS.

## Suspension and springs
**Requirements:** support the vehicle load, isolate the body from road irregularities, maintain wheel alignment and road contact, resist roll, pitch and squat, and minimise unsprung mass.

- **Leaf spring:** stacked curved steel leaves, simple and strong; common on heavy vehicles and rear axles.
- **Coil spring:** compact and used with dampers; common in independent suspensions.
- **Independent suspension:** each wheel moves separately - MacPherson strut (front), double wishbone, trailing arm and multi-link (rear).
- **Air suspension:** compressible air springs with a compressor, height sensors and ECU; it adjusts ride height and stiffness automatically.
- **Dampers:** shock absorbers dissipate energy, controlling oscillation.

## Brakes
Brakes convert kinetic energy to heat. Types:
- **Mechanical:** cable or rod operated, drum with shoes; simple, used as parking brakes.
- **Hydraulic:** pedal -> master cylinder -> brake lines -> wheel cylinders or calipers; uses incompressible brake fluid, often with a vacuum booster.
- **Air brakes:** compressor, reservoir and brake chambers; used on heavy commercial vehicles.

**Drum brake shoe arrangement:** leading and trailing shoes; the leading shoe is self-energising in forward motion. **Disc brakes:** a caliper presses pads onto a rotor; better fade resistance and cooling. **ABS (anti-lock braking system):** purpose is to prevent wheel lock so steering control is retained and stopping distance on most surfaces is reduced. Components: wheel-speed sensors, ECU and hydraulic modulator. Operation cycles pressure hold, decrease and increase based on wheel slip (optimum slip is roughly 10-20 percent).

## Vehicle electronics
- **ECUs** control engine, transmission, ABS, body and infotainment functions; the engine control module is one of many.
- **Sensors** (MAP, MAF, oxygen, knock, crank/cam, wheel speed, radar, camera, ultrasonic) convert physical quantities into signals; **actuators** (injectors, ignition coils, throttle motor, solenoids) act on them.
- **Architecture:** distributed architecture uses many ECUs on shared buses; zonal architecture groups functions into a few zone controllers with a central gateway, reducing wiring.
- **Protocols:** CAN (differential, multi-master broadcast, up to 1 Mbit/s), LIN (single-wire, low-speed master-slave), Ethernet (high bandwidth for ADAS and infotainment).

## Electric vehicle components and energy flow
The main components are the battery pack, battery management system (BMS), inverter, electric motor/generator, onboard charger, DC-DC converter and thermal management.

Energy flow during driving: battery -> inverter -> motor -> wheels. During regenerative braking: wheels -> motor (as generator) -> inverter -> battery.

## On-board diagnostics and ADAS
**OBD:** the system monitors emission and subsystem health, illuminates the malfunction indicator lamp and stores diagnostic trouble codes (DTCs, e.g. P for powertrain, B body, C chassis, U network) that a scan tool reads.

**ADAS:** driver assistance using sensors - cameras, radar, LiDAR and ultrasonic - and SAE automation levels 0-5 (0 no automation, 5 full autonomy). Examples include lane departure warning (LDWS), lane-change assist, adaptive cruise control, automatic emergency braking (AEB), driver monitoring and autonomous vehicles.

**Exam tip:** Be ready to explain one ADAS feature sensor-to-actuator, e.g. AEB: radar/camera detects obstacle -> ECU decides -> brakes actuate.

## Quick self-check
1. Name three functions of a suspension system. Answer: Support the load, isolate the body from road shocks and keep the wheels in contact with the road.
2. What is the purpose of ABS? Answer: To prevent wheel lock during braking, keeping steering control and reducing stopping distance.
3. Differentiate CAN, LIN and Ethernet. Answer: CAN - robust multi-master bus; LIN - low-speed single-wire master-slave; Ethernet - high-bandwidth backbone.
