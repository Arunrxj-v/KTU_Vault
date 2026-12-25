# POWER ELECTRONICS (ECT322) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module connects the converters of the earlier modules to real loads. It examines DC motor drives, fed from converters and controlled in speed and torque, and induction motor drives, then surveys residential, industrial and electric-utility applications of power electronics.

## DC Motor Drives
A separately excited DC motor has:

- back emf Eb = k·φ·ω
- torque T = k·φ·Ia
- armature equation Va = Eb + Ia·Ra + La·dIa/dt

Speed control methods:
- **Armature voltage control** (below base speed): with constant flux, speed is proportional to Va - a wide range at rated torque.
- **Field flux control** (above base speed): reducing φ raises speed at constant power (field weakening).

Converter-fed drives:
- **Controlled-rectifier feed:** two-quadrant operation (motoring and inversion).
- **Chopper (DC-DC) feed** from a DC supply: a buck chopper gives a variable Va (regenerative braking needs a two-quadrant chopper).
- **Four-quadrant operation:** forward/reverse motoring and braking.
- In closed loop, speed feedback adjusts the firing angle or duty cycle. Complications include discontinuous current at light load, and ripple.

**Exam tip:** Remember that motoring means the converter supplies power, while braking requires the converter to invert (return energy) - explain it using Eb versus Va.

## Induction Motor Drives
The squirrel-cage induction motor is rugged and maintenance-free, so its drives dominate industry.

- Synchronous speed Ns = 120 f / P and slip s = (Ns − Nr)/Ns.
- Torque is approximately proportional to (V/f)² at low slip, so keeping V/f constant keeps the flux (and hence the torque capability) constant.
- **V/f control** is the simplest open-loop method: a voltage-source PWM inverter varies both V and f.
- **Sensorless / vector (field-oriented) control** decouples the flux- and torque-producing components of stator current, giving a much better dynamic response.
- Braking: regenerative, dynamic (DC injection) and plugging.

**Exam tip:** Explain why V and f must be varied together - otherwise the flux saturates at low f and the torque collapses.

## Residential Applications
- Switched-mode power supplies, chargers, LED and fluorescent lamp ballasts.
- Dimmers (AC phase control), fan regulators, induction cookers, microwave ovens.
- Washing machines, air conditioners and refrigerators with variable-speed compressor drives (energy saving).
- UPS units for computers.

## Industrial Applications
- Variable-frequency drives for pumps, fans and conveyors - a major energy saver.
- Soft starters for motors (reduce inrush current).
- Welding, electroplating, electrolysis, induction and arc furnaces.
- Power supplies for process control, HVDC transmission terminals, static VAR compensators and active filters.
- Servo drives, robotics and CNC spindle drives.

## Electric Utility Applications
- **HVDC transmission** (line-commutated and voltage-source converters) for long distances and asynchronous interconnection.
- **FACTS** devices (SVC, STATCOM, TCSC) for reactive power and voltage control.
- **Distributed generation:** grid-tied solar and wind inverters, energy storage.
- **Solid-state circuit breakers, tap changers and harmonic filters.**
- Concerns: harmonics injected into the grid, power quality, and the need for standards (e.g. IEEE 519).

**Exam tip:** A common 9-mark question asks you to explain any one application area with a block diagram - the VFD or the UPS is the safest choice.

## Quick self-check
1. *How is DC motor speed controlled below base speed?* - By varying the armature voltage while keeping the field flux constant.
2. *Why keep the V/f ratio constant in an induction motor drive?* - To hold the air-gap flux constant and hence preserve the torque capability.
3. *Give one utility application of power electronics.* - HVDC transmission, or a static VAR compensator for reactive power control.
