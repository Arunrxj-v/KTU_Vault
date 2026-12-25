# Power Quality (EE465) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Power quality describes how well the voltage and current waveforms delivered to a load match the ideal sinusoidal supply. This module classifies the main disturbances, explains their sources and effects, why they matter, and how grid-connected renewable generation interacts with them.

## Power quality phenomenon: need for concern
Power quality (PQ) is the set of limits on voltage and current characteristics that let equipment work as intended. Poor PQ causes malfunction, overheating, data loss, nuisance tripping, reduced equipment life and economic loss: utilities face complaints and penalties, customers face downtime. Modern loads (electronics, drives) are both sensitive to distortion and sources of it.

## Types of power quality disturbances
- **Transients:** sudden short-duration changes. **Impulsive** (lightning, switching) and **oscillatory** (capacitor switching, resonance). Origin: lightning, switching, faults.
- **Short-duration voltage variations:** **interruption** (voltage near zero), **sag/dip** (10-90% of nominal), **swell** (110-180%), caused by faults, heavy-load switching and motor starting.
- **Long-duration voltage variations:** sustained over-voltage, under-voltage, outage.
- **Voltage unbalance:** unequal phase magnitudes or angles from unbalanced loads or faults; causes motor heating and negative-sequence currents.
- **Waveform distortion:** **harmonics** (multiples of the fundamental), **notching** (commutation of converters), **flicker** (low-frequency amplitude modulation causing lamp annoyance).

Also: voltage fluctuations, DC offset and interharmonics.

## Sources and effects
Sources: nonlinear loads (rectifiers, SMPS, VFDs, arc furnaces), faults, switching, motor starting, lightning and grid-connected inverters.

Effects: transformer and capacitor heating, motor derating, false protection tripping, data corruption, metering errors, audible noise and flicker.

## Power quality issues of grid-connected renewable energy systems
Wind and solar inverters inject variable, intermittent power and harmonics. Solar PV adds DC-AC conversion harmonics; wind turbines cause flicker and voltage fluctuations during gusts; fault ride-through requirements can conflict with inverter protection (operating conflicts). Typical issues: voltage rise at the point of common coupling, reverse power flow, harmonic resonance with capacitor banks and islanding. Solutions: grid codes, harmonic filters, reactive power control, energy storage and correct protection coordination.

**Exam tip:** Classify a disturbance first by duration and magnitude, then by waveform - a reliable way to structure an answer.

## Quick self-check
1. Define a voltage sag. - A short-duration RMS voltage reduction to 10-90% of nominal.
2. Name two harmonic sources. - Rectifier/SMPS loads and arc furnaces (also saturable transformers).
3. Why do renewable inverters raise PQ concerns? - Variable output, harmonics, flicker, voltage rise and islanding risks.
