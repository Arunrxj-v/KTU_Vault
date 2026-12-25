# Microwaves & Antennas (ECT401) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module defines antennas and their radiation mechanism, develops the basic antenna parameters, states the reciprocity, Helmholtz and duality theorems, and derives the far fields of short and half-wave dipoles.

## Antenna Fundamentals
An antenna is a transducer between guided waves on a transmission line and radiated waves in space.
- **Radiation mechanism:** accelerating charges (time-varying currents) launch electromagnetic fields; the radiation fields fall as 1/r, while reactive fields fall faster.
- **Polarisation:** the orientation of the electric field (linear, circular, elliptical).
- **Types:** wire (dipole, monopole, loop), aperture (horn, parabolic), microstrip, array, and reflector antennas.
- **Applications:** broadcasting, radar, mobile and satellite communication, WiFi.

## Basic Antenna Parameters
- **Radiation pattern:** a plot of field or power versus direction; the main lobe, side lobes, nulls and beamwidth describe it.
- **Radiation power density** W = |E|²/(2η0) (W/m²) and **radiation intensity** U = r²W (W/sr).
- **Radiation resistance:** Rr = 2Prad/|I|², related to total radiated power.
- **Beamwidth:** angular width between half-power (−3 dB) points.
- **Directivity:** D = Umax/Uavg = 4π·Umax/Prad.
- **Antenna efficiency:** ηa = Prad/Pinput (includes conduction and reflection losses).
- **Gain:** G = ηa·D; **beam efficiency** is the fraction of power in the main beam.
- **Bandwidth:** frequency range over which parameters remain acceptable.
- **Input impedance:** Zin = Rin + jXin; the antenna should be matched to the feed.
- **Radiation efficiency** and **effective aperture area:** Ae = λ²D/4π.
- **Effective height:** relates open-circuit voltage to incident field, Voc = he·E.
- **Antenna noise temperature:** equivalent noise temperature of received noise, important in satellite links.

## Theorems
- **Reciprocity theorem:** an antenna's transmitting and receiving patterns are identical.
- **Helmholtz theorem:** a vector field is determined by its divergence and curl (with boundary conditions).
- **Duality theorem:** swapping E↔H and ε↔μ converts solutions of one boundary-value problem into the complementary problem (no proof required) - useful for slots and complementary antennas.

## Short Dipole
A short dipole of length l ≪ λ carries an approximately uniform current I.
- Far electric field: Eθ = jη0·I·l·sinθ·e^(−jβr)/(2λr).
- Radiation resistance: Rr = 20π²(l/λ)² ≈ 790(l/λ)² Ω.
- Directivity 1.5 (1.76 dBi), and the pattern is a doughnut with nulls along the axis.

## Half-Wave Dipole (far-field derivation)
For a λ/2 dipole the current is sinusoidal, I(z) = Im cos(βz) for |z| ≤ λ/4. Integrating the retarded vector potential gives
Eθ = jη0·Im·cos((π/2)cosθ)·e^(−jβr)/(2πr·sinθ).
The pattern is slightly more directive than the short dipole (D = 1.64, 2.15 dBi), and Rr ≈ 73 Ω, which matches 50-75 Ω feeds well. **Exam tip:** the half-wave dipole far-field derivation is a standard long question.

## Quick self-check
1. Define directivity. - Maximum radiation intensity divided by average radiation intensity, D = 4πUmax/Prad.
2. What is the radiation resistance of a half-wave dipole? - About 73 Ω.
3. State the reciprocity theorem. - The transmitting and receiving properties of an antenna are the same.
