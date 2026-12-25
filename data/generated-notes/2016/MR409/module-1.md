# Micro Electro Mechanical Systems (MR409) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces MEMS and the materials used to make them - especially silicon - then surveys the mechanical building blocks found in commercial MEMS, passive structures such as nozzles, common sensors (pressure, mass flow, acceleration) and actuators (microvalves, micropumps).

## Introduction to MEMS
**Definition:** Micro Electro Mechanical Systems (MEMS) are miniaturised devices that integrate electrical and mechanical functions - sensors, actuators and electronics - on a common substrate, fabricated with IC-compatible batch processes. Feature sizes range from about a micrometre to a millimetre.
- Advantages: small size, low power, high precision, batch fabrication (low unit cost), integration with electronics.
- Examples: accelerometers in phones, pressure sensors, inkjet heads, DMD mirrors.

## Materials for MEMS: silicon
- **Why silicon:** abundant, IC-compatible, excellent mechanical properties (Young's modulus ~170 GPa, high yield strength, no fatigue), and piezoresistivity.
- **Structure:** diamond-cubic crystal; common wafer orientations (100), (110), (111). Properties depend on orientation - anisotropic etching exploits this: in KOH, the (111) plane etches very slowly, acting as an etch stop and giving precise V-grooves.
- **Forms:** single-crystal, polycrystalline silicon (structural layers), SOI wafers, and porous silicon.
- Silicon compounds: SiO2 (insulation, sacrificial layer, mask), Si3N4 (mask, stress layer), SiC (harsh-environment devices).

**Exam tip:** Explain why (111) planes are used as an etch stop in KOH - the answer is bond density, hence etch rate.

## Other materials
- **Shape memory alloys (SMA):** e.g. NiTi - shape memory effect and superelasticity; thermally actuated, large force/displacement but slow and power-hungry.
- **Polymers:** SU-8 (thick resists), PDMS (microfluidics, soft lithography), polyimide - cheap, biocompatible, flexible.
- **Silicon compounds and metals:** Au, Al, Cr for electrodes and reflective layers; diamond-like carbon for coatings.

## Commercial MEMS structures and systems
- **Beams:** flexures and springs (resonators, supports).
- **Cantilevers:** AFM probes, resonant mass sensors.
- **Plates:** mirror plates (DMD), electrode plates (capacitive sensing).
- **Diaphragms:** pressure sensors, microphones, micropumps.
- **Passive structures:** fluid nozzles and inkjet nozzles (thermal-bubble and piezoelectric ejection).

## MEMS sensors
- **Piezoresistive pressure sensor:** a thin diaphragm deflects under pressure; diffused piezoresistors near the edge change resistance, read in a Wheatstone bridge. Output voltage V ∝ (ΔR/R) × Vb, with ΔR/R = G ε.
- **Mass flow sensor:** thermal anemometer principle - a heater and temperature sensors; flow cools upstream/downstream elements, giving a temperature difference proportional to mass flow.
- **Acceleration sensor:** a proof mass on springs; F = ma, displacement x = ma/k (k = spring constant), sensed capacitively or piezoresistively. Resonance ωn = sqrt(k/m) sets the bandwidth.

**Exam tip:** Compare capacitive and piezoresistive accelerometers - sensitivity, noise, temperature drift, power.

## MEMS actuators
- **Micro mechanical valves:** passive check valves or active valves; used in drug delivery, microfluidics.
- **Micro pumps:** reciprocating diaphragm pumps with check valves, actuated electrostatically, piezoelectrically or thermally.
- Actuation principles: electrostatic (F = εAV²/(2d²)), piezoelectric, thermal (bimorph), magnetic.

## Quick self-check
1. Why is silicon preferred for MEMS? - Excellent mechanical properties, IC compatibility, batch fabrication, piezoresistivity and good thermal properties.
2. How does a piezoresistive pressure sensor work? - Diaphragm deflection strains piezoresistors in a Wheatstone bridge, giving a voltage proportional to pressure.
3. Give the electrostatic force between two plates. - F = εAV²/(2d²).
