# Fundamentals of Electric and Hybrid Vehicles (MNMUT309) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module examines the drivetrains that deliver propulsion: hybrid electric drive-train topologies and power-flow control, electric drive-train topologies, fuel-efficiency analysis, sizing of the drive system and propulsion motor, and switching techniques in hybrid electric powertrains.

## Basic concept of hybrid traction
Hybrid traction combines two or more energy converters (usually an ICE and one or more electric machines) with an energy storage system, so the vehicle can draw propulsion power from either source. The electric machine can act as a motor (drive) or generator (regenerate), letting the controller shift load between engine and battery for efficiency.

## Hybrid drive-train topologies
- **Series hybrid:** engine → generator → battery → motor → wheels. The ICE never drives the wheels directly. Simple control, the engine can run at optimum efficiency, good for city driving; needs large machines.
- **Parallel hybrid:** engine and motor both connect to the wheels through a gearbox. Both can drive; no generator path; efficient on highways but mechanically complex.
- **Series-parallel (power-split):** a planetary gear splits power between mechanical and electrical paths, combining the strengths of both.
- **Complex hybrid:** multiple machines with several operating modes.

**Exam tip:** draw the three standard block diagrams - series, parallel, series-parallel - because sketch questions are common.

## Power-flow control in hybrid drive-trains
The controller decides in real time how much power comes from the engine, battery and motor/generator, using rule-based or optimisation strategies (thermostat, equivalent consumption minimisation). It must respect battery SOC limits, engine efficiency maps and driver demand. Objectives: minimise fuel consumption, keep SOC balanced and meet drivability.

## Fuel-efficiency analysis
Efficiency = useful output energy / input fuel energy. Hybrid gains come from:
- Regenerative braking recovery.
- Engine-off at idle and low load.
- The engine operating near its best-efficiency region.
- Reduced engine transients.

Analysis compares the energy-path losses at each operating point (engine map, motor map, battery round-trip ≈ 85-95%).

## Electric drive-train topologies
- **Single-motor front-wheel drive** - motor → reducer → differential.
- **Dual-motor all-wheel drive** - independent front/rear or left/right motors.
- **In-wheel motor** - the motor sits in the hub.
- **Battery-electric architecture** - battery, inverter, motor, controller, charger.

Power flow is bidirectional: battery → inverter → motor for traction, and reverse during regeneration.

## Sizing the electric vehicle drive system
Sizing selects motor power, torque, battery energy and voltage to satisfy performance requirements: maximum speed, gradeability and acceleration. Steps:
1. Estimate road-load power at top speed: P = Ft·v.
2. Check grade-climbing force at low speed.
3. Check acceleration (e.g. 0-100 km/h) from tractive force versus inertia.
4. Select a motor whose peak torque exceeds the maximum demand and whose continuous rating covers the average.
5. Size the battery for energy (range) and power (discharge C-rate), accounting for depth of discharge.

**Exam tip:** "Sizing the propulsion motor" usually wants power-speed-torque requirement logic, not a single number.

## Sizing the propulsion motor
Continuous power must cover cruise and grade; peak power must cover acceleration. The torque-speed envelope is constant torque up to base speed and constant power (field weakening) above it. Efficiency maps guide operating-point selection, and the gear ratio matches the motor's base speed to the vehicle's top speed.

## Switching techniques in hybrid electric powertrains
Power-electronics converters use switching devices (IGBT, MOSFET, SiC) controlled by PWM. Techniques include:
- **PWM (pulse-width modulation)** - duty cycle sets the average voltage.
- **SPWM / SVPWM** - sinusoidal modulation for AC motor drives.
- **Hard switching** - simple but with high losses.
- **Soft switching (ZVS/ZCS)** - zero-voltage or zero-current switching reduces losses.
- **Hysteresis/current control** - fast torque control for the motor.

**Exam tip:** list each technique with a one-line purpose - a standard 3-mark question.

## Quick self-check
1. Which topology lets the engine run independently of road speed? Series hybrid.
2. What is the aim of power-flow control? Minimise fuel use while maintaining SOC and drivability.
3. What is SVPWM? Space-vector PWM, a modulation method for three-phase inverters with better DC-link utilisation.
