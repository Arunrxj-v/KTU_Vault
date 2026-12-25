# Autotronics (MRT402) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module lays the automotive foundation: how the engine, drive train, starting and charging, ignition, suspension, brakes and steering work together, and how sensors and actuators let an electronic control unit manage powertrain and chassis behaviour. It then introduces the key sensors - throttle position, MAP, lambda, detonation and emission - that feed the ECU.

## The Engine and Its Components
The engine converts the chemical energy of fuel into mechanical work through the four strokes - intake, compression, combustion (power) and exhaust.
- **Block and head** house cylinders, pistons, valves, camshaft and crankshaft.
- **Piston-rod-crank mechanism** converts reciprocating motion into rotation.
- **Valve train** controls breathing; camshaft timing decides when valves open.
- **Cooling and lubrication systems** keep temperature and friction in check.
**Exam tip:** Be able to label the major parts and state each function in one line.

## Drive Train
The drive train transmits engine torque to the wheels: clutch, gearbox, propeller shaft, differential and axles.
- **Clutch** engages and disengages power smoothly.
- **Gearbox** matches engine speed-torque to road demand.
- **Differential** lets driven wheels turn at different speeds in a curve while splitting torque.
- **Final drive** multiplies torque at the wheels.

## Starting and Charging Systems
- **Starter motor** cranks the engine using a high-current DC motor and a solenoid-driven pinion.
- **Alternator** (three-phase AC with rectifier) charges the battery and powers loads while running.
- **Battery** supplies cranking energy and stabilises voltage.
- The charging circuit regulates voltage (about 13.5-14.5 V) through the regulator.

## Ignition System
The ignition system must fire the spark at the right instant with enough energy.
- **Conventional (coil and distributor):** contact breaker switches primary current; the coil steps up voltage; the distributor routes it to the plugs.
- **Electronic ignition:** crank/cam sensors, ECU and coil packs give accurate dwell and timing, better at high speed and with less maintenance.
- **Spark timing** advances with speed and load; excessive advance causes knock.

## Suspension, Brakes and Steering
- **Suspension:** springs, dampers and linkages isolate the body from road inputs while keeping tyres in contact; independent versus dependent layouts.
- **Brakes:** hydraulic disc/drum systems convert kinetic energy to heat; ABS modulates pressure.
- **Steering:** rack-and-pinion converts wheel rotation into tie-rod motion; hydraulic or electric assistance reduces effort.

## Sensors and Actuators for Powertrain and Chassis
Sensors convert physical quantities into electrical signals; actuators convert ECU commands back into action (injectors, coils, throttle motor, solenoids).

### Throttle Position Sensor (TPS)
A potentiometer or Hall element on the throttle shaft reports opening angle; the ECU uses it for fuelling, ignition timing and shift decisions.

### Manifold Absolute Pressure (MAP) Sensor
Measures intake manifold pressure and hence load. A capacitive or piezoelectric element gives a voltage proportional to pressure; the ECU combines it with rpm to calculate airflow.

### Lambda Sensor
The oxygen sensor in the exhaust compares exhaust O2 with ambient air and generates a voltage indicating rich or lean mixture. The ECU uses it in closed-loop fuel control to keep lambda near 1 for the three-way catalyst.

### Detonation (Knock) Sensor
A piezoelectric accelerometer on the block detects the high-frequency vibration of knock; the ECU retards spark timing to protect the engine.

### Emission Sensors
Additional sensors monitor exhaust and evaporative emissions (NOx, temperature, tank pressure) so the ECU can meet norms and diagnose faults.

**Formula note:** Air-fuel ratio AFR = mass of air / mass of fuel; lambda = AFR actual / AFR stoichiometric (about 14.7 for petrol).

## Quick self-check
1. What does the differential do? - Lets driven wheels rotate at different speeds while distributing torque.
2. Why use a MAP sensor? - It infers load from manifold pressure and rpm, cheaply and with fast throttle response.
3. How does the ECU react to knock? - It retards ignition timing (and may enrich the mixture) to stop detonation.
