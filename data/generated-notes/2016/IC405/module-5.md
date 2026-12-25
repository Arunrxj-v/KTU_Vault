# Communication Engineering (IC405) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module looks at how modulated signals travel from transmitter to receiver: transmission lines, antennas and radio propagation, followed by a brief survey of major communication systems. These physical layers set the practical limits on range and quality.

## Transmission lines
A transmission line guides energy between source and load and is characterised by distributed inductance L and capacitance C.

- Characteristic impedance Z₀ = √(L/C); for a lossless line it is purely resistive.
- The reflection coefficient Γ = (Z_L − Z₀) / (Z_L + Z₀); standing wave ratio SWR = (1 + |Γ|)/(1 − |Γ|).
- Reflections waste power and distort pulses, so lines are terminated in their characteristic impedance or matched with stubs/transformers.
- Velocity factor v = c / √ε_r determines line wavelength.

**Exam tip:** Maximum power transfer occurs when Z_L = Z₀; a quarter-wave transformer matches real impedances as Z₀' = √(Z_in Z_L).

## Antennas and propagation
An antenna converts guided waves into radiated fields and back.

- Radiation resistance, gain G, directivity D and efficiency η: G = ηD.
- Effective aperture A_e relates received power to incident power density: P_r = S A_e.
- Friis transmission equation: P_r / P_t = G_t G_r (λ / 4πd)².
- Propagation mechanisms: ground wave, sky wave (ionospheric), space wave (line-of-sight), plus tropospheric scatter and satellite paths.
- Free-space path loss increases as 20 log d and 20 log f.

Example: doubling the distance reduces received power by 6 dB.

**Exam tip:** Remember the difference between gain and directivity - efficiency is the factor that links them.

## Overview of communication systems
- Terrestrial microwave and satellite links provide long-haul and broadcast coverage.
- Optical fibre systems use WDM to exploit enormous bandwidth with low loss.
- Mobile cellular systems reuse frequencies in cells and hand off calls between base stations.
- Radar and navigation systems use the same modulation and propagation principles.

## Quick self-check
1. What is the characteristic impedance of a lossless line? - Z₀ = √(L/C).
2. Define antenna gain. - The ratio of radiated power density in the best direction to that of an isotropic radiator, including losses.
3. What is free-space path loss proportional to? - (4πd/λ)², i.e. it rises with distance and frequency.
