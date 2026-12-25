# Optical Communication (EC405) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the active devices of an optical link: light sources (LEDs and laser diodes), photodetectors (PIN and APD), receiver noise and performance (SNR, BER), coherent detection, and optical amplifiers including EDFA and Raman amplifiers.

## Optical Sources: LEDs and Laser Diodes
- **LEDs:** spontaneous emission from forward-biased p-n junctions (surface-emitting or edge-emitting). They are cheap, reliable, have a broad spectrum (30-60 nm), low output power, and are suitable for multimode short links. Their modulation bandwidth is limited.
- **Laser diodes (LDs):** stimulated emission in a Fabry-Perot cavity with cleaved mirrors. They give narrow spectral width, high power, high coherence and high modulation bandwidth, but are temperature-sensitive and more expensive.
Key characteristics: output power versus drive current (P-I curve), spectral width, threshold current, modulation response and coupling efficiency. **Modulators** using LEDs/LDs include direct current modulation and external modulators (electro-optic Mach-Zehnder). Coupling with fibers uses lenses or butt coupling; coupling efficiency is limited by the mode-field mismatch. **Exam tip:** compare LED and LD in a table.

## Optical Detectors
Photodetectors convert optical power into current: I = R·P.
- **Quantum efficiency:** η = (number of electron-hole pairs generated)/(number of incident photons) = R·hν/q.
- **Responsivity:** R = I/P = ηq/hν (A/W), rising with wavelength up to the cutoff.
- **PIN photodiode:** an intrinsic layer between p and n regions widens the depletion region, reducing capacitance and increasing bandwidth; it has no internal gain.
- **APD (avalanche photodiode):** a high reverse field creates impact ionisation and internal multiplication M, raising sensitivity at the cost of excess noise and a higher bias voltage.

## Optical Receivers
A **direct-detection receiver** consists of the photodetector, a front-end amplifier, an equaliser and a decision circuit.
- **Noise sources:** shot noise from the signal current, dark current, and thermal (Johnson) noise of the amplifier.
- **SNR** is the ratio of signal power to total noise power; it sets the error probability.
- **BER** (bit error rate) is the fraction of wrongly decided bits; for on-off keying with Gaussian noise, BER = Q(SNR/2), where Q is the Gaussian tail function.
- **Coherent detection** mixes the received signal with a local oscillator laser, preserving amplitude and phase; it supports phase-shift keying and higher spectral efficiency but needs frequency and phase locking.

## Optical Amplifiers
- **EDFA (erbium-doped fiber amplifier):** an erbium-doped silica fiber is pumped at 980 nm or 1480 nm; stimulated emission amplifies signals near 1550 nm. It offers high gain (20-40 dB), wide bandwidth and bit-rate transparency, but adds amplified spontaneous emission (ASE) noise.
- **Raman amplifier:** uses stimulated Raman scattering in the transmission fiber itself, with a pump about 13 THz above the signal; distributed amplification and low noise, needing high pump power.
Key metrics: gain, bandwidth, noise figure and saturation output power. **Exam tip:** draw the EDFA energy-level diagram and list its advantages.

## Quick self-check
1. Define responsivity. - Photocurrent per unit optical power, R = ηq/hν (A/W).
2. What is the advantage of an APD over a PIN detector? - Internal avalanche gain improves sensitivity.
3. What pump wavelengths are used for an EDFA? - 980 nm and 1480 nm.
