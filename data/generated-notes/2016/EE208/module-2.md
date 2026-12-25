# Measurements and Instrumentation (EE208) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers bridge circuits for the precise measurement of resistance, inductance and capacitance, and then the sensors and systems used to measure physical parameters such as flow, level, pressure, temperature and humidity, ending with data acquisition.

## Wheatstone bridge
Four arms R1, R2, R3, Rx with a galvanometer between the junctions and an excitation source.
- Balance condition: R1/R2 = R3/Rx, i.e. Rx = R2 R3 / R1.
- Used for medium resistances (roughly 1 ohm to 1 Mohm).
- Sensitivity is maximum when all arms are comparable; the bridge is immune to supply-voltage variation at balance.

## Kelvin bridge
A modified Wheatstone bridge with additional ratio arms to eliminate the effect of contact and lead resistance.
- Used for very low resistances (below about 1 ohm): motor windings, cable resistance, shunts.
- Balance: Rx = (R2/R1) * Rs, where Rs is the standard low resistor.

## Maxwell's bridge
Measures unknown inductance with a standard capacitor and resistors.
- Balance gives Lx = R2 R3 C4 and Rx = (R2 R3) / R1 (for the standard series form).
- Suited to medium-Q coils; the Schering bridge is preferred for capacitors.
**Exam tip:** Draw the bridge, write Z1 Z3 = Z2 Z4 as the general AC balance condition, then equate real and imaginary parts.

## Schering bridge
Measures capacitance and its loss (dissipation factor).
- Balance: Cx = C1 R4 / R3 and Rx = R3 C4 / C1; tan(delta) = omega C4 R4.
- Used for insulation testing at high voltage since the arms carry low voltage.

## Measurement of physical parameters
- Flow: orifice/venturi with differential pressure, rotameter, turbine, electromagnetic and ultrasonic flowmeters.
- Displacement: potentiometric, LVDT, capacitive, strain-gauge.
- Liquid level: float, bubbler, differential pressure, ultrasonic, capacitance.
- Humidity/moisture: wet-and-dry bulb psychrometer, hair hygrometer, capacitive and resistive hygrometers.
- Velocity: pitot tube, anemometer, tachometer.
- Force: strain-gauge load cells, piezoelectric.
- Pressure: Bourdon tube, diaphragm, bellows, manometers.
- Temperature: thermocouple, RTD, thermistor, bimetallic strip, pyrometer.

## Data acquisition systems
A DAQ system conditions analog sensor signals and converts them to digital data.
- Components: sensors, signal conditioning (amplifiers, filters, isolation), multiplexer, sample-and-hold, ADC, controller/computer, software.
- Key specifications: resolution (bits), sampling rate (Nyquist criterion), accuracy, channel count, range.
- Used for process monitoring, laboratory experiments and automated testing.

## Quick self-check
1. Balance condition of a Wheatstone bridge? - R1/R2 = R3/Rx.
2. Which bridge measures very low resistance? - The Kelvin double bridge.
3. Why is the Schering bridge used for insulation testing? - It measures capacitance and loss angle with low-voltage arms while the test voltage is applied to the specimen.
