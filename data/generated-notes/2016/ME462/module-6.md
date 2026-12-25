# Propulsion Engineering (ME462) - Module 6
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The final module applies the rocket equation to flight, introduces staging, and covers the facilities and measurement ideas used to test a rocket motor safely.

## Velocity in simplified vertical flight
For a rocket in vacuum with no gravity, the Tsiolkovsky rocket equation gives

`ΔV = Ve ln(m0/mf) = Isp g0 ln(m0/mf)`

where m0 is the initial and mf the final mass. With gravity and drag:

`ΔV = Ve ln(m0/mf) − g t − (drag loss)`.

In vertical flight the altitude is obtained by integrating velocity, while gravity loss (∫g dt) and drag loss are subtracted from the ideal ΔV. Vehicle attitude (pitch, yaw, roll) and gravity-turn steering shape the trajectory.

## Staging of rockets
Staging discards empty tanks and structures, reducing the mass that must be accelerated. For n stages:

`ΔV_total = Σ Ve_i ln(m0_i/mf_i)`.

The payload fraction improves as the number of stages grows, but complexity and cost grow too, so 2-4 stages are typical. Stage mass ratio and structural coefficient determine the gain.

## Rocket testing and facilities
Ground tests include static firing on a thrust stand (measuring thrust, chamber pressure, temperatures and mass flow), component tests (pumps, injectors, igniters) and cryogenic tests. Test facilities need:
- Propellant storage, transfer and pressurisation.
- Thrust measurement (load cells) and data acquisition.
- A flame deflector, trench and deluge water for cooling and sound suppression.
- A remote control room and blast containment - personnel are kept at a safe distance.

Safeguards: exclusion zones, hazard analysis, emergency shutdown, firefighting, weather restrictions, and inspection of hardware before and after the test.

## Measurement system terminology
- **Accuracy:** closeness to the true value.
- **Precision:** repeatability of readings.
- **Sensitivity:** output change per unit input change.
- **Resolution:** smallest detectable change.
- **Range/span:** limits of measurement.
- **Calibration:** comparison against a known standard.
- **Error/uncertainty:** systematic (bias) and random components.

Transducers convert thrust, pressure, temperature and strain into electrical signals.

## Flight testing
Flight tests verify the complete vehicle: launch sequence, staging, guidance and telemetry. Data are telemetered to ground stations, and the test is instrumented to measure accelerations, pressures, temperatures and vehicle attitude; results are compared with predictions.

**Exam tip:** distinguish static (ground) testing - safe, instrumented, full thrust - from flight testing, which proves the whole system but is expensive and risky.

## Quick self-check
1. Write the rocket equation. - ΔV = Ve ln(m0/mf).
2. Why is staging used? - To discard empty mass and improve the payload fraction.
3. Define accuracy and precision. - Accuracy is closeness to the true value; precision is repeatability.
