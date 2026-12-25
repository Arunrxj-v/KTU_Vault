# Microwaves & Antennas (ECT401) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the microwave frequency range, cavity resonators, hybrid microwave circuits and scattering parameters, and the semiconductor devices (tunnel and Gunn diodes) used as microwave sources.

## Microwaves: Spectrum, Features and Applications
Microwaves occupy roughly 300 MHz-300 GHz (wavelength 1 m-1 mm) between radio and infrared waves.
- **Frequency bands:** L (1-2 GHz), S (2-4), C (4-8), X (8-12), Ku, K, Ka (26-40 GHz), etc. - the IEEE radar bands.
- **Features:** short wavelength, high frequency, line-of-sight propagation, large bandwidth, and interaction with matter that enables heating.
- **Advantages:** huge bandwidth, high directive gain with small antennas, radar resolution.
- **Disadvantages:** limited range, atmospheric attenuation, expensive components, line-of-sight requirements.
- **Applications:** radar, satellite and point-to-point communication, microwave ovens, medical and industrial heating, spectroscopy.
- **Atmospheric propagation effects:** attenuation by rain, fog and snow, absorption by oxygen (60 GHz) and water vapour (22 GHz), and refraction/ducting.

## Cavity Resonators
A cavity resonator is a closed conducting box supporting standing electromagnetic waves. TE and TM modes are reviewed from waveguide theory. For a **rectangular cavity** (a×b×d), the resonance frequency is
f(m,n,p) = (c/2)·sqrt((m/a)² + (n/b)² + (p/d)²).
- **Q factor:** Q = ω0·(stored energy)/(power loss) = ω0U/P. Losses come from wall conduction and dielectric or coupling losses; unloaded Q can be thousands.
- **Excitation and tuning:** probes, loops or apertures couple energy in; tuning is done with screws, dielectric slugs or by changing dimensions.
- **Re-entrant cavity:** the inner post concentrates electric field in a small gap, lowering the resonant frequency for a given size; used in klystrons and oscillators.

## Microwave Hybrid Circuits
Junction and coupler components include:
- **E-plane Tee:** series tee - the arm divides the field of the two side arms; the E-arm is out of phase.
- **H-plane Tee:** shunt tee - the H-arm is in phase with the side arms.
- **Magic Tee (hybrid tee):** combines E- and H-plane tees; ports are isolated in pairs and it splits power equally.
- **Hybrid ring (rat race):** a ring junction giving 180° or 0° phase differences between outputs.
- **Two-hole directional coupler:** couples a fraction of power in one direction; characterised by coupling, directivity and isolation.
- **Isolator:** one-way transmission from a ferrite + magnet arrangement.
- **Circulator:** routes power cyclically between ports (Y-junction ferrite circulator).
- **Phase shifter and attenuator:** change phase or amplitude, using ferrite or PIN-diode elements.

## Scattering Parameters
The S matrix relates incident and reflected waves: b = S·a.
- **Properties:** for a reciprocal network S is symmetric; for a lossless network S is unitary (SᵀS* = I). |Sij|² is the power ratio.
- **Formulation:** E-plane tee, H-plane tee, magic tee and directional coupler each have characteristic S matrices derived from symmetry, reciprocity and power conservation. Example: for a lossless E-plane tee, S13 = S23 = 1/√2, S33 = S11 = S22 = ½, and the E-arm is isolated from itself appropriately.
**Exam tip:** derive the S matrix of an E-plane or magic tee using symmetry and unitary conditions.

## Microwave Semiconductor Devices
- **Tunnel diode:** heavy doping gives a thin depletion layer and a negative-resistance region in the I-V characteristic due to quantum tunnelling; used in low-power oscillators and amplifiers at very high frequencies.
- **Gunn diode:** a transferred-electron device in GaAs/InP. Electrons transfer from a high-mobility valley to a low-mobility valley when the field exceeds a threshold, producing negative differential resistance and current oscillations. Modes: Gunn (transit-time), limited space-charge accumulation (LSA), delayed and quenched domains. Used for X-band and higher oscillators.

## Quick self-check
1. What is the resonant frequency of a rectangular cavity? - f = (c/2)·sqrt((m/a)² + (n/b)² + (p/d)²).
2. What property must the S matrix of a lossless reciprocal network have? - It is unitary and symmetric.
3. What is the principle of the Gunn diode? - Transferred electron effect giving negative differential resistance.
