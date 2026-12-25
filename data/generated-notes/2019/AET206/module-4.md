# Measurements and Instrumentation (AET206) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with transducers that convert physical quantities into electrical signals, and with the oscilloscope - the universal tool for observing them. It covers classification, common sensor types, CRT and digital scopes, measurement techniques and special scopes.

## Transducer classification
- A **transducer** converts one form of energy into another; a **sensor** is the element that responds to the measurand.
- Classified by principle (resistive, inductive, capacitive, piezoelectric, thermoelectric, photoelectric) or by application (active - generates a signal like a thermocouple; passive - needs excitation like an RTD).
- Selection criteria: range, sensitivity, linearity, accuracy, response time, environment and cost.

## Strain gauges and force/displacement transducers
- **Strain gauge:** resistance changes with strain, ΔR/R = GF × ε, where GF is the gauge factor (about 2 for metal foil). Bonded to a member, it measures surface strain; a Wheatstone bridge converts ΔR to voltage.
- Temperature compensation uses a dummy gauge or self-compensating bridge.
- **Force:** load cell = strain-gauged elastic element.
- **Displacement:** potentiometer, LVDT (linear variable differential transformer - AC excitation, output proportional to core displacement, excellent linearity and no contact), capacitive and inductive pickups.

## Temperature transducers and other sensors
- **RTD:** resistance increases with temperature, nearly linear (Pt100 is standard), stable and accurate but slow.
- **Thermistor:** large, non-linear resistance change (NTC most common), sensitive but limited range.
- **Thermocouple:** Seebeck EMF between two dissimilar metals proportional to temperature difference; wide range, small and fast, but needs cold-junction compensation.
- **Hot-wire anemometer:** a heated wire cooled by flow; the cooling rate gives velocity.
- **Piezoelectric transducer:** charge produced under stress (quartz, PZT); used for dynamic pressure, force and vibration, but cannot measure static quantities.

## Oscilloscope: CRT and deflection systems
- **CRT:** electron gun (cathode, grid, anodes), deflection plates and fluorescent screen.
- **Vertical deflection system:** attenuator, amplifier and delay line; sets volts/division and input coupling.
- **Horizontal deflection system:** time-base sweep generator and amplifier; sets time/division.
- **Trigger system:** synchronises the sweep to the signal so the waveform appears stationary.
- Probes (×1, ×10) present a high impedance and attenuate the signal; specifications include bandwidth, rise time, sensitivity and input impedance.

**Exam tip:** Compensate a ×10 probe and check volts/division before measuring - an uncompensated probe distorts the displayed waveform.

## Oscilloscope measurement techniques and special scopes
- Measure amplitude (peak, peak-to-peak, RMS), period, frequency, phase difference (using dual trace or Lissajous figures) and rise time.
- Use the correct probe compensation and triggering; avoid loading the circuit.
- **Storage oscilloscope:** retains a transient waveform for later viewing (digital storage scopes sample and store).
- **Sampling oscilloscope:** samples a repetitive signal over many cycles to capture very fast waveforms beyond the real-time bandwidth limit.

## Quick self-check
1. What does the gauge factor of a strain gauge represent? - The fractional resistance change per unit strain.
2. Which transducer is used for dynamic pressure only? - The piezoelectric transducer.
3. What is the purpose of the trigger in an oscilloscope? - To synchronise the sweep with the signal for a stable display.
