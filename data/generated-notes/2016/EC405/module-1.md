# Optical Communication (EC405) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the optical fiber communication link, the principles that guide light inside a fiber, and the transmission impairments that limit performance. It covers fiber structure and materials, numerical aperture and V number, fiber types, attenuation mechanisms, dispersion and nonlinear effects.

## Optical Fiber Communication System
An optical fiber link converts an electrical signal into light, guides it through a fiber and converts it back at the receiver. The block diagram has:
- Transmitter: source drive circuit, light source (LED or laser diode) and modulator.
- Channel: optical fiber, possibly with splices, connectors, repeaters or amplifiers.
- Receiver: photodetector (PIN or APD), amplifier and decision circuit.
Advantages include enormous bandwidth, very low attenuation, immunity to electromagnetic interference, electrical isolation, small size, security and abundant silica. Disadvantages include fragility, precise splicing needs, higher cost and conversion losses. **Exam tip:** draw the block diagram and list advantages/disadvantages for a short-answer question.

## Structure and Materials of Optical Fiber
An optical fiber is a dielectric waveguide with three regions:
- **Core:** high-refractive-index glass (n1) that carries the light.
- **Cladding:** lower-index glass (n2 < n1) that confines light by total internal reflection.
- **Coating/buffer, strength members and outer jacket:** protect the fiber mechanically.
Core diameters are 8-10 µm (single-mode) and 50 or 62.5 µm (multimode); the cladding is 125 µm. Silica is doped with GeO2 (core) and F or B2O3 (cladding) to set the refractive index; plastic fibers serve short links.

## Principle of Light Guidance
Light is confined by total internal reflection at the core-cladding boundary: rays above the critical angle θc = sin⁻¹(n2/n1) reflect back into the core.
- **Acceptance angle** θa is the largest input angle that is still guided.
- **Numerical aperture:** NA = sin θa = sqrt(n1² − n2²), a measure of light-gathering capacity.
- **V number:** V = (2πa/λ)·NA, where a is core radius and λ the wavelength.
In step-index fiber V sets the mode count; single-mode operation requires V < 2.405. **Exam tip:** NA and V-number derivations are frequent short-answer questions.

## Types of Fibers
- **Step-index fiber:** index changes abruptly; rays take different paths, so intermodal dispersion is large.
- **Graded-index fiber:** index falls smoothly toward the cladding, bending rays sinusoidally and equalising path times; intermodal dispersion is much smaller.
- **Single-mode fiber:** core about 8-10 µm, one mode (V < 2.405), no intermodal dispersion; best for long-haul links.
- **Multimode fiber:** larger core, many modes, cheap connectors but modal dispersion; used in LANs.
- **Photonic crystal fiber:** air holes guide light by index or bandgap effects, allowing unusual dispersion and low loss.

## Transmission Characteristics: Attenuation and Losses
Attenuation limits repeater spacing and is expressed as α(dB/km) = -(10/L)·log10(Pout/Pin).
- **Absorption losses:** OH⁻ ion absorption (peak near 1380 nm), UV/IR tail and impurity absorption.
- **Linear scattering:** Rayleigh scattering from index fluctuations, varying as 1/λ⁴ and dominating at short wavelengths.
- **Nonlinear scattering:** stimulated Raman (SRS) and Brillouin (SBS) scattering at high powers.
- **Bend losses:** macrobending (beyond the critical radius) and microbending (random distortions).
Silica fibers have minima near 1310 nm (zero dispersion) and 1550 nm (lowest loss, 0.2 dB/km).

## Dispersion and Nonlinear Effects
Dispersion broadens pulses and causes intersymbol interference.
- **Intermodal dispersion:** different modes travel different path lengths (multimode only).
- **Chromatic dispersion:** material dispersion (wavelength dependence of n) plus waveguide dispersion, expressed as D (ps/nm·km).
- **Polarization mode dispersion (PMD):** the two polarizations travel at different speeds due to birefringence.
- **Dispersion-modified fibers:** dispersion-shifted fiber moves zero dispersion to 1550 nm; non-zero shifted fiber avoids four-wave mixing.
- **Nonlinear effects:** self-phase modulation, cross-phase modulation, four-wave mixing (Kerr effect), SRS/SBS.
- **Solitons:** pulses balancing chromatic dispersion against self-phase modulation, preserving shape over long distances. **Exam tip:** distinguish material from waveguide dispersion.

## Quick self-check
1. What is the numerical aperture of a fiber with n1 = 1.48 and n2 = 1.46? - NA = sqrt(1.48² − 1.46²) ≈ 0.242.
2. What V-number condition gives single-mode operation? - V < 2.405.
3. Which loss mechanism dominates at short wavelengths? - Rayleigh scattering, which falls as 1/λ⁴.
