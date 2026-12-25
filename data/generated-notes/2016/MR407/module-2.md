# Autotronics (MR407) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Engine management is the heart of automotive electronics: it decides when to inject fuel and when to fire the spark. This module covers ignition systems, petrol and diesel fuel injection, electronic clutches and power steering, with attention to the sensors and actuators that close each control loop.

## Engine ignition systems

The ignition system produces a high-voltage spark at the right crank angle to ignite the compressed mixture.

- **Conventional (breaker-point) ignition:** battery, ignition coil, distributor, contact breaker and spark plugs. The contact breaker interrupts the primary current; the coil's secondary winding produces 15-30 kV.
- **Electronic ignition (EI):** transistor or ECU switches the coil current using crank position signals; no mechanical points, better dwell control and spark accuracy.
- **Distributorless / coil-on-plug:** one coil per cylinder, fired by the ECU; enables knock-based individual retard and multi-spark.

Key concepts: dwell time (primary current build-up), ignition timing advance (with speed and load), and knock control. Modern engines use closed-loop timing around a knock limit.

**Past KTU question:** Illustrate and describe the engine ignition system.

## Petrol fuel injection

Carburettors meter fuel by airflow, but they cannot meet modern emission and driveability requirements. Electronic fuel injection (EFI) meters fuel under ECU control.

- **Components:** fuel tank, electric pump, filter, pressure regulator, fuel rail, injectors, ECU, sensors (MAP, MAF, TPS, lambda, coolant temperature, crank position).
- **Operation:** the ECU computes the base pulse width from air mass (speed-density or mass-air), then trims it with lambda feedback and corrections for temperature, acceleration and battery voltage.
- **Types:** single-point (throttle-body) and multi-point (MPFI), where one injector serves each cylinder near its intake port; sequential, batch or simultaneous firing.
- **Advantages:** precise air-fuel ratio, lower emissions, better power and cold starting.

**Past KTU question:** Describe the fuel injection system with the help of a neat block diagram.

## Diesel fuel injection

In a diesel engine, fuel is injected into highly compressed hot air and ignites spontaneously.

- **Inline or distributor pump with mechanical governors:** older technology.
- **Unit injector:** pump and nozzle integrated per cylinder, cam driven.
- **Common rail (CRS):** a high-pressure pump feeds a shared rail; the ECU controls injector solenoids or piezo stacks independently of engine angle, allowing pilot, main and post injections, high pressure (1500+ bar) and precise timing.
- Pressures must be very high for fine atomisation; rail pressure, injection duration and timing are closed-loop controlled.

**Past KTU question:** Explain the working of high-pressure diesel fuel injection with a simple figure.

## Electronic clutch

An electronic clutch replaces the mechanical cable with an ECU-controlled actuator.

- Sensors: clutch pedal position, engine speed, gear position, vehicle speed.
- Actuator: electro-hydraulic or electromechanical (motor + ball screw).
- Benefits: consistent bite point, anti-stall assistance, smoother automatic-manual gearbox shifts, wear compensation.
- It is a core building block of automated manual transmissions (AMT) and dual-clutch transmissions (DCT).

**Past KTU question:** Draw and write about the electronic clutch.

## Steering systems

The steering system transmits driver input to the road wheels while providing feedback.

- **Manual steering:** rack and pinion; high effort at low speed.
- **Hydraulic power steering (HPS):** engine-driven pump and rotary valve; assistance proportional to torsion-bar twist.
- **Electro-hydraulic (EHPS):** electric pump, better efficiency.
- **Electric power steering (EPS):** an electric motor assists directly; the ECU uses torque, steering-angle and vehicle-speed sensors. Benefits: variable assistance, no engine drag, enables lane-keeping and auto-park integration.

**Past KTU question:** What is the function of the steering system in a vehicle? Briefly explain any one steering system.

## Quick self-check

1. **What is dwell time?** The time the primary coil current is allowed to build before the spark.
2. **What is the advantage of common-rail diesel injection?** Injection pressure and timing are decoupled from engine speed and controlled electronically.
3. **Which sensors does EPS use?** Torque sensor, steering-angle sensor and vehicle-speed sensor.
