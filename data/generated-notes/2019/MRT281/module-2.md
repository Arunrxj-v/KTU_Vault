# Introduction to Sensors and Actuators (MRT281) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers magnetic sensor theory - VR sensors, solid-state sensors, speed and position sensing, noise - and linear actuators: modelling, fast-acting solenoid types (disk, plunger, ball, conical), applications and the long-stroke fuel pump.

## Theory of magnetic sensors
Magnetic sensors transduce magnetic field into electricity through several effects:
- **Hall effect:** a current-carrying plate in a perpendicular field develops a transverse voltage VH = (I·B)/(n·e·t) - the basis of Hall switches and speed sensors.
- **Variable reluctance (inductive):** a coil around a magnet senses flux change as a toothed wheel passes.
- **Magnetoresistive (AMR/GMR):** resistance depends on field direction and magnitude.
- **Fluxgate:** a saturable core measures DC field precisely.

## Magnetic sensor analysis
Analysis treats the sensor as a source-field-target chain: target field → flux path through the sensor → conversion (voltage, resistance, frequency). Important parameters: sensitivity, linear range, saturation, temperature drift, hysteresis, bandwidth and SNR. The output is usually a function of air gap and target geometry.

## VR sensors
A variable reluctance sensor is a coil wound on a permanent-magnet core. As a ferromagnetic gear tooth passes, the air gap changes, the flux changes, and Faraday's law induces a voltage: e = -N·dφ/dt. The output amplitude rises with speed and gap variation; frequency is proportional to speed × teeth. Advantages: passive, robust, wide temperature range. Disadvantages: no output at zero speed, speed-dependent amplitude, noise sensitivity.

**Exam tip:** explain why a VR sensor cannot detect a stationary target - no flux change, no EMF.

## Solid-state sensors
Hall, magnetoresistive and giant magnetoresistive sensors are solid state: no moving parts, small, able to detect static fields and zero-speed targets, with digital outputs. They need a supply but give cleaner signals than VR sensors.

## Magnetic sensor applications and speed-sensor requirements
Applications: wheel speed (ABS), crankshaft/camshaft position, motor commutation, gear-tooth counting, proximity and position detection, current sensing.

Requirements: wide operating temperature, high sensitivity at low speed, stable amplitude, EMI immunity, small air-gap tolerance, fast response, durability in oil and dust, and compatibility with target tooth geometry.

## Magnetic position sensor applications
Throttle position, steering angle, seat and valve position, pedal position and robot joints - using Hall or magnetoresistive elements to measure field angle or distance.

## VR sensor noise
Noise sources: ignition and motor EMI, speed-dependent amplitude, air-gap variation, tooth runout, ring-gear damage. Mitigations: shielded twisted cable, hysteresis zero-crossing detection, filtering, grounding and a stable target gap.

## Mathematical model for linear actuators
A solenoid actuator can be modelled as an electrical RL circuit coupled to a mechanical system:
- **Electrical:** V = R·i + L·di/dt + i·(dL/dx)·(dx/dt) = R·i + d(Li)/dt.
- **Magnetic force:** Fm = ½·i²·dL/dx.
- **Mechanical:** m·ẍ + b·ẋ + k·x = Fm - Fload.

Each term: V supply, R coil resistance, L position-dependent inductance, m mass, b damping, k spring stiffness. The solution gives the stroke-time response: force peaks at small gap, speed depends on L/R versus mass.

**Exam tip:** write the three equations (electrical, magnetic, mechanical) and explain each term - the classic 9-mark answer.

## Fast-acting solenoid actuators
- **Disk solenoid:** a flat disk armature attracted to a core - short stroke, high force, fast.
- **Plunger solenoid:** a cylindrical plunger inside a coil - longer stroke.
- **Ball solenoid:** a spherical armature - low inertia, very fast.
- **Conical solenoid:** conical pole faces concentrate flux - high force at small gaps.

Applications: fuel injectors, valves, relays, brakes and door locks.

## Applications and long-stroke fuel pump
They serve automotive injectors, hydraulic valves, compressors, transmission solenoids and industrial automation. A **long-stroke fuel pump** uses a long-travel solenoid to drive a piston, with stroke set by coil current and spring return - trading force for stroke compared with short-gap injectors.

## Quick self-check
1. Why does a VR sensor need a moving target? It needs a changing flux to induce an EMF.
2. Write the magnetic force expression for a solenoid. Fm = ½·i²·dL/dx.
3. Name two speed-sensor requirements. Wide temperature range and stable amplitude at low speed.
