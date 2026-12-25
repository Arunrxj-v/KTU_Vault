# Aircraft Systems and Instruments (AO403) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module examines engine instruments: tachometers, temperature and pressure gauges, the pressure-sensing elements behind them, and specific engine indications such as oil pressure, manifold pressure, engine pressure ratio (EPR) and the synchroscope. It closes the course by connecting instrumentation to engine health monitoring and safe operation.

## Tachometers
Tachometers indicate engine (or propeller) speed. Types:

- **Mechanical:** centrifugal or magnetic-drag type driven by a shaft.
- **Electrical:** a small generator driven by the engine whose output voltage/frequency is proportional to speed.
- **Electronic:** a pulse pickup (magnetic or optical) counted digitally.
- **N1/N2 tachometers** on jet engines show fan/compressor and core speeds as percentages of design RPM.

Key points: RPM limits are marked with green/yellow/red arcs; propeller RPM is controlled by the governor, and the tachometer tells the pilot what the governor achieved.

**Exam tip:** know at least two types with their principle - electrical (generator) and mechanical (centrifugal) are the usual expected answers.

## Temperature gauges
Engine temperature must be monitored for limits: CHT/EGT on piston engines, TIT/ITT/EGT on jets.

Types by sensing principle:

- **Thermocouple:** two dissimilar metals produce an emf proportional to the junction temperature difference (the Seebeck effect) - the standard for EGT/TIT.
- **Resistance thermometer:** a resistance element (platinum/nickel) changes with temperature, measured by a bridge circuit.
- **Bimetallic / capillary / vapour-pressure types:** older mechanical instruments.
- **Radiometer (optical) sensors** for turbine blade temperature in advanced engines.

Key points: EGT is the primary jet start/operating limit indicator; a rising EGT trend can indicate deterioration or a hot start.

## Pressure gauges and types of pressure
Pressure types: absolute (referenced to vacuum), gauge (referenced to atmosphere), and differential (between two points). Engine instruments usually measure gauge or differential pressure.

Types of pressure gauges: Bourdon tube, diaphragm and capsule, bellows, and electrical transducers (strain-gauge, capacitive, piezoelectric).

## Pressure sensing elements
- **Bourdon tube:** a curved flattened tube that straightens under pressure - high pressures, robust.
- **Diaphragm:** a flexible membrane deflecting under pressure - low pressures, good for differential measurement.
- **Capsule/bellows:** stacks of diaphragms/bellows for magnifying small pressure changes - used in altimeters, VSI, ASI.
- **Electrical transducers:** convert pressure to a voltage for remote display - modern glass-cockpit standard.

Key points: the element's deflection is transformed into a pointer movement or electrical signal; materials must tolerate fuel, oil and temperature.

**Exam tip:** match each sensing element to its typical application (Bourdon = high pressure, diaphragm = differential/low pressure, capsule = air data).

## Oil pressure gauge
Measures the pressure in the engine oil gallery, typically from a tapping after the pump and filter. A Bourdon tube or differential pressure transmitter drives the cockpit indication. Normal range is marked; low pressure may indicate pump failure, leakage, blockage or low level, while high pressure suggests a stuck relief valve or cold oil.

Key points: oil pressure is a primary engine health indicator - know the action for low pressure (reduce power, land as soon as practicable).

## Manifold pressure gauge
For piston engines, manifold absolute pressure (MAP) indicates the pressure in the intake manifold, aneroid-operated against a sealed reference. It is the primary measure of power at a given RPM: open throttle → close to ambient pressure; with the engine stopped it reads ambient; at idle it reads low (high vacuum).

Key points: MAP and RPM together define the power setting; avoid over-boosting at low RPM.

## Engine pressure ratio (EPR)
EPR = turbine discharge pressure / compressor inlet pressure - the ratio of exhaust (tailpipe) to inlet pressure. It is a direct measure of jet thrust and is used as the target/limit parameter on turbofan engines, especially for setting take-off power. An EPR gauge compares the two pressures in a differential capsule; EPR is less sensitive to inlet distortion than fan speed alone, which is why it is preferred for thrust setting.

Key points: thrust ≈ f(EPR); EPR probes must be protected from icing and blockage; N1 is used as backup.

**Exam tip:** EPR's advantage over N1 for thrust indication is a standard short-answer point.

## Synchroscope
A synchroscope indicates the relative phase/speed difference between two engines driving propellers (or generators) so the pilot can synchronise them - matching RPM removes beat noise and reduces vibration/fatigue.

Key points: it displays the phase difference; the pilot uses it together with the propeller RPM controls. For multi-engine propeller aircraft, synchronising and synchrophasing (matching blade angle) reduce noise and vibration.

## Quick self-check
1. Which sensing element would you use for a high-pressure oil gauge? - A Bourdon tube (or an electrical pressure transducer in modern aircraft).
2. What is EPR and why is it used? - Turbine discharge pressure divided by compressor inlet pressure; it is a direct, robust measure of thrust.
3. What does a thermocouple rely on? - The Seebeck effect - an emf proportional to the temperature difference between two dissimilar metal junctions.
