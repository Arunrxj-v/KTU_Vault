# MEASUREMENTS AND INSTRUMENTATION (EET203) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers bridge methods for measuring resistance, inductance and capacitance, then surveys the measurement of physical parameters such as flow, displacement, level, humidity, velocity, force, pressure and temperature, ending with data acquisition systems.

## Measurement of resistance: Wheatstone and Kelvin bridges
- **Wheatstone bridge:** four resistive arms with the detector across the diagonal; balance when R1/R2 = R3/R4 (products of opposite arms equal). Suited to medium resistance, roughly 1 Ω to 1 MΩ.
- **Kelvin (double) bridge:** two sets of ratio arms with the unknown in the low-resistance outer circuit; six coils and four ratio arms minimise lead and contact resistance. Suited to very low resistance, below 1 Ω (cables, shunts).
**Exam tip:** Choose Wheatstone for medium R and Kelvin for low R - the reason is lead and contact resistance, not sensitivity alone.

## Measurement of inductance: Maxwell's bridge
Maxwell's bridge balances the unknown inductance against a known capacitance in the opposite arm.
- With the unknown Lx in arm 1 and R4 in parallel with C4 in arm 4: Lx = R2R3C4 and Rx = R2R3/R4.
- Coil Q factor: Q = ωLx/Rx = ωC4R4.
- The balance equations are independent of frequency, which makes the bridge convenient.
**Exam tip:** Capacitance is a more accurate standard than inductance, which is why Maxwell's bridge uses C4 to measure Lx.

## Measurement of capacitance: Schering's bridge
Schering's bridge measures capacitance and dissipation factor, with the unknown capacitor in arm 1.
- Balance gives Cx = C3R4/R2 and Rx = R2C4/C3.
- Dissipation factor D = tan δ = ωC4R4, independent of the unknown.
- It is widely used for high-voltage capacitor testing because the arms can be arranged with the detector near ground.
**Exam tip:** For an ideal capacitor D is zero; a small D indicates low dielectric loss.

## Measurement of physical parameters
- **Flow:** orifice/venturi with differential pressure, rotameter, turbine and electromagnetic flowmeters.
- **Displacement:** potentiometers, LVDT, capacitive and strain-gauge types.
- **Liquid level:** float, bubbler, ultrasonic and capacitance probes.
- **Humidity and moisture:** hygrometers, resistive/capacitive sensors, psychrometers.
- **Velocity:** hot-wire and vane anemometers, pitot tube.
- **Force and pressure:** strain-gauge load cells, Bourdon tube, diaphragm, piezoelectric sensors.
- **Temperature:** thermocouples, RTDs, thermistors, bimetallic strips.
**Exam tip:** Link each parameter to a sensing principle - answers usually ask for two or three examples with a one-line principle.

## Data acquisition systems
A DAQ system captures physical signals for processing and storage.
- Signal path: sensor → signal conditioning → multiplexing → sample-and-hold → ADC → processor/storage.
- Key specifications: resolution (bits), sampling rate (Nyquist criterion), accuracy and channel count.
- Standalone or computer-based DAQ is used in monitoring and control.
**Exam tip:** The ADC is the heart of the DAQ - quote resolution and sampling rate when describing one.

## Quick self-check
1. Which bridge measures very low resistance? - The Kelvin double bridge.
2. What is the balance condition of a Wheatstone bridge? - R1/R2 = R3/R4.
3. What does the Schering bridge measure? - Capacitance and dissipation factor.
