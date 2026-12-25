# Aerospace Engineering And Navigation Instrumentation (IC463) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Aircraft instrumentation tells the pilot and flight systems what the aircraft is doing relative to the air, the ground and its own axes. This module covers the classical flight instruments built around the pitot-static system and gyroscopic references, and how they are presented in modern cockpits.

## Pitot-static instruments
The pitot tube faces the airflow and senses total pressure P_t; the static port senses ambient pressure P_s. Dynamic pressure q = P_t − P_s.

- Airspeed indicator: q = ½ρV², so V = √(2q/ρ). Indicated airspeed (IAS) is corrected to calibrated airspeed (CAS) for position error, then true airspeed (TAS) for density: roughly TAS ≈ IAS / √(ρ/ρ₀).
- Altimeter: a barometer calibrated to pressure altitude. In the ISA, pressure falls about 1 hPa per 27 ft near sea level.
- Vertical speed indicator: differentiates static pressure change over time with a calibrated leak; shows rate of climb or descent.
- Mach meter combines airspeed and altitude to show M = V/a, where a is the local speed of sound.

Example: if q = 100 Pa and ρ = 1.225 kg/m³, V = √(200/1.225) ≈ 12.8 m/s.

**Exam tip:** Blocked pitot or static sources cause characteristic errors - know them (altimeter frozen, airspeed behaves like an altimeter with a blocked static).

## Gyroscopic instruments
A gyroscope relies on rigidity in space and precession.

- Attitude indicator (artificial horizon): a vertical gyro drives the horizon display.
- Heading indicator (directional gyro): a horizontal gyro shows heading but drifts and needs alignment to a magnetic compass.
- Turn coordinator/turn indicator: a rate gyro shows rate of turn, with an inclinometer showing slip/skid coordination.
- Gyro drift is corrected by slaving to magnetic flux valves in modern systems.

**Exam tip:** Rigidity resists changing the spin axis direction; precession is the response to an applied torque at 90° to it.

## Magnetic compass and displays
The direct-reading magnetic compass shows magnetic heading but suffers from turning/acceleration errors and dip. Remote-reading compass systems use a flux valve and magnetometer to provide a stable heading reference.

## Cockpit presentation
- Classic "six-pack": airspeed, attitude, altimeter, turn coordinator, heading, vertical speed.
- Glass cockpits use EFIS displays with air data computers and inertial reference units.
- Colour coding, annunciators and warning systems reduce pilot workload.

**Exam tip:** Remember the standard arrangement and the error sources of each instrument for short-answer questions.

## Quick self-check
1. What pressure does the airspeed indicator use? - Dynamic pressure, the difference between total and static pressure.
2. Which gyro property keeps the spin axis fixed in space? - Rigidity (conservation of angular momentum).
3. Why does a heading indicator need periodic alignment? - It drifts from real heading due to earth rotation and bearing friction.
