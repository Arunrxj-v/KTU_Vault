# Introduction to Sensors and Actuators (MRT281) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module combines automotive solenoid applications - gasoline, natural gas and diesel injectors, compressor valves and transmission solenoids - with rotary actuators: disk, claw-pole and cylindrical designs, their analysis, electromagnetic excitation circuits, magnetic parts, permanent magnets and applications.

## Gasoline injectors
A gasoline (petrol) injector is a fast solenoid valve that meters fuel into the intake or cylinder. A coil pulls a plunger off its seat for a pulse width set by the ECU; fuel pressure and pulse width determine the quantity. Requirements: millisecond response, tight stroke and durability over millions of cycles. Types include port and direct injection (higher pressure, finer atomisation).

## Natural gas injectors
CNG/LNG injectors meter gaseous fuel from a regulated rail. Gas is compressible, so a larger flow area and a different valve design are needed compared with liquid injectors; sealing and response time dominate the design. Used in bi-fuel and dedicated gas vehicles.

## Diesel fuel injectors
Diesel injectors withstand very high pressure (common rail often above 1000 bar) and inject near the end of compression. Solenoid or piezoelectric actuators control needle lift with precise timing and multiple injection events (pilot, main, post). Materials, sealing and control precision are critical.

**Exam tip:** compare gasoline, gas and diesel injectors by fuel state, pressure, actuator type and control.

## Compressor solenoid valves
Compressor solenoid valves control refrigerant flow, clutch engagement or capacity modulation in air-conditioning and refrigeration compressors. They must withstand high pressure, temperature and oil; designs include pilot-operated valves where a small solenoid controls a larger main valve.

## Transmission solenoids
Transmission solenoids control hydraulic pressure in automatic gearboxes - shift solenoids, line-pressure solenoids (variable force) and torque-converter clutch solenoids. They are pulse-width-modulated proportional devices operating in hot hydraulic oil; response and contamination tolerance are essential.

## Disk rotary actuators
A disk rotary actuator uses a flat disk-shaped armature that rotates between poles. Analysis: electromagnetic torque arises from the pull of the disk against pole faces; torque depends on pole area, gap flux density squared and excitation current. Design choices: number of poles, disk thickness and air gap. The excitation electromagnetic circuit (core → gap → disk) determines flux. The toothed magnetic part concentrates flux; permanent-magnet versions use PM bias plus coil excitation. Applications: limited-angle actuation and valves.

## Claw-pole rotary actuators
Claw-pole actuators have a stator with interlocking "claws" surrounding a rotor. Analysis: flux is driven axially through the coil and returns radially through the claws; the pole count sets torque ripple. Design: claw geometry, toothed magnetic part and PM placement. Excitation circuit: ring coil plus claw stator. Advantages: compact, integrated PM, high torque density. Applications: automotive cam phasers, EGR valves and throttle control.

## Cylindrical rotary actuators
Cylindrical rotary actuators use a cylindrical rotor inside a stator, with PM and excitation windings. The PM provides bias flux and the excitation electromagnetic circuit modulates it for torque in either direction. The toothed magnetic structure shapes the flux path. Compared with disk and claw-pole types they suit continuous rotation and higher inertia.

## Rotary actuator applications
- **Disk:** short-stroke valve positioning, dampers.
- **Claw-pole:** throttle bodies, EGR, cam phasing.
- **Cylindrical:** servo drives, pumps, robotics.

The actuator type influences system performance through torque density, response time, cost and controllability.

## Quick self-check
1. Why do diesel injectors need special materials? Very high pressure and temperature plus precise metering.
2. What is the main advantage of claw-pole actuators? Compact construction with high torque density.
3. What sets the torque in a disk rotary actuator? Pole area, gap flux density and excitation current.
