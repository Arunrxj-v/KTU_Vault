# Microwaves & Antennas (ECT401) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers microwave tubes - two-cavity and reflex klystrons, the travelling-wave tube and the magnetron - and the basic microwave measurement techniques including power, VSWR, frequency, impedance, attenuation, network analysis and anechoic chambers.

## Two-Cavity Klystron
The klystron uses velocity modulation of an electron beam.
- Electrons are accelerated by a DC beam voltage and pass through the **buncher cavity**, where the RF field speeds some electrons and slows others.
- **Velocity modulation** converts into **bunching** during drift in the drift space, so the beam becomes density-modulated.
- The **catcher cavity** extracts RF energy from the bunched beam.
Output power and efficiency depend on beam voltage, beam current and drift length; klystrons give high power at centimetre wavelengths and are used in radar and particle accelerators.

## Reflex Klystron
A single cavity both modulates and extracts energy; a repeller electrode reflects the beam back through the cavity.
- Electrons are velocity modulated, bunch in the retarding field, and return to deliver energy.
- The **mode number N** gives the optimum transit time: the repeller voltage is set so bunched electrons arrive during the maximum accelerating field.
- Power output and efficiency are moderate (a few percent to tens of percent); it is a simple, tunable low-power oscillator.

## Traveling-Wave Tube (TWT)
A helix (a slow-wave structure) reduces the axial phase velocity of an RF wave to approximately the electron velocity.
- Electrons interact continuously with the travelling wave along the tube, so the TWT amplifies over a broad bandwidth.
- **Helix TWT amplification process:** electrons bunch in the axial RF field and give energy to the wave; gain grows exponentially along the tube.
- It has high gain and very wide bandwidth but lower efficiency and requires a focusing magnetic field.

## Magnetron Oscillator
The cylindrical magnetron has a cathode at the centre and a multi-cavity anode block in a transverse DC magnetic field.
- Electrons follow curved paths; with the **cyclotron angular frequency** ωc = eB/m, the electron cloud forms rotating spokes that excite the cavity resonators.
- The π-mode resonance supports high-power oscillations at high efficiency; used in radar and microwave ovens.

## Microwave Measurements
- **Power:** bolometer, thermistor and calorimeter methods.
- **VSWR:** slotted line measurement of the voltage maxima and minima, VSWR = (1+|Γ|)/(1−|Γ|), or a directional coupler.
- **Frequency and wavelength:** cavity wavemeter or slotted-line distance between minima.
- **Insertion loss and attenuation:** power meter comparison with and without the device, or the substitution method.
- **Impedance:** slotted-line measurement of VSWR and the position of the minimum gives the complex load.
- **Network analyser:** measures S parameters versus frequency (VNA for amplitude/phase, T/R calibration removes systematic errors).
- **Anechoic chamber:** a shielded room lined with absorbing material to measure antennas without reflections. **Exam tip:** describe the slotted-line impedance measurement procedure.

## Quick self-check
1. What converts velocity modulation into bunching? - Drift in the drift space of the klystron.
2. What is the cyclotron frequency? - ωc = eB/m.
3. How is VSWR found from the reflection coefficient? - VSWR = (1+|Γ|)/(1−|Γ|).
