# Mechatronics (BM362) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Sensors convert physical quantities into usable signals. This module covers terminology, common sensors for displacement, strain, force, pressure and temperature, the signal conditioning needed to interface them to a controller, and the criteria for selecting a sensor.

## Basic terms
- **Sensor**: an element that responds to a physical quantity and produces a signal related to it.
- **Transducer**: a device that converts one form of energy into another; many sensors are transducers.
- **Actuator**: converts a signal into a physical action.
- **Active** sensors need external power (e.g., a strain gauge); **passive** sensors generate their own signal (e.g., a thermocouple).

Performance terms: range and span; **sensitivity** (output change per input change); **resolution** (smallest detectable change); **accuracy** versus **precision**; linearity; hysteresis; repeatability; zero drift; threshold; bandwidth; calibration.

## Displacement and proximity
- **Potentiometer**: a sliding contact changes resistance; simple and cheap but wears and is slow.
- **LVDT**: a movable core changes the coupling between coils; high resolution, no contact, but needs AC excitation and demodulation.
- **Capacitive sensor**: capacitance changes with plate gap; good for tiny displacements.
- **Eddy-current sensor**: detects conductive targets without contact.
- **Encoders**: optical or magnetic, incremental or absolute, widely used for motor position.
- **Proximity switches**: inductive, capacitive, optical and Hall-effect types.

## Strain, force and pressure
- **Strain gauge**: a foil resistance changes with strain. Gauge factor GF = (ΔR/R)/(ΔL/L) = (ΔR/R)/ε.
- **Wheatstone bridge**: converts the small resistance change into a voltage; quarter, half and full bridges. For a quarter bridge, V_out ≈ (ΔR/(4R)) V_supply.
- **Load cell**: a spring element with strain gauges bonded to it.
- **Pressure**: Bourdon tube, diaphragm with strain gauges, piezoresistive and piezoelectric sensors.
- **Torque**: shaft-mounted strain gauges or magnetoelastic devices.

## Temperature
- **RTD** (e.g., Pt100): resistance rises almost linearly with temperature; accurate and stable but slow.
- **Thermistor**: a semiconductor with a large, non-linear change; NTC types are common; sensitive and cheap.
- **Thermocouple**: two dissimilar metals generate a Seebeck emf; wide range and fast, but the signal is small and needs cold-junction compensation.
- **Semiconductor and infrared sensors** suit special cases.

## Signal conditioning
Resistance, inductance and capacitance changes must be converted to voltage, then **amplified** (instrumentation amplifier), **filtered** (noise and anti-aliasing), linearised and isolated. The **ADC** sets resolution (bits) and sample rate; the Nyquist criterion requires sampling above twice the highest signal frequency. Calibration is done statically (zero and span) and dynamically.

## Sensor selection
Consider range, accuracy, resolution, response time, environment (temperature, vibration, corrosion), output type, reliability, power and cost.

## Quick self-check
1. **Differentiate sensor and transducer.** A sensor senses a physical quantity; a transducer converts one energy form to another - many sensors are transducers.
2. **Why is a Wheatstone bridge used with strain gauges?** It converts a tiny resistance change into a measurable voltage and compensates for temperature effects.
3. **State one advantage and one limitation of a thermocouple.** Wide temperature range and fast response; but a small non-linear output needing cold-junction compensation.
