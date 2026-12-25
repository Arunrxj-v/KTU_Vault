# VLSI Circuit Design (ECT304) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers VLSI fabrication: crystal growth and wafer preparation, epitaxy, oxidation, diffusion and ion implantation, lithography, etching and deposition, followed by the twin-tub MOSFET fabrication sequence.

## Crystal growth and wafer preparation
- **Material preparation:** electronic-grade polysilicon from sand (SiO2), purified by the Siemens process (trichlorosilane + H2 → Si + HCl).
- **Czochralski (CZ) process:** a seed crystal is dipped into molten silicon and pulled slowly while rotating; dopants in the melt set the resistivity. Pull rate and temperature control the crystal diameter.
- **Wafer preparation:** cropping, diameter grinding, orientation flats, slicing (ID saw or wire saw), lapping, etching, polishing, cleaning (RCA clean) and inspection.

## Epitaxy
- **Epitaxy** grows a single-crystal layer on a lattice-matched substrate.
- **Molecular beam epitaxy (MBE):** beams of atoms or molecules in ultra-high vacuum deposit on a heated substrate; very precise thickness and abrupt junctions, but slow and expensive.
- **Vapour-phase epitaxy (VPE)** is faster and common in production.
- Epitaxy is used for buried layers and lightly doped collector or drift regions.

## Thermal oxidation
- **Dry oxidation:** Si + O2 → SiO2; slower and denser, preferred for gate oxides.
- **Wet oxidation:** Si + 2H2O → SiO2 + 2H2; much faster, used for thick field oxide.
- Deal–Grove model: x² + A·x = B·t, with x the oxide thickness and A, B process constants. Oxidation consumes silicon: about 0.44 of the oxide thickness lies below the original surface.

## Diffusion and ion implantation
- **Diffusion:** dopant atoms move down a concentration gradient at high temperature; Fick's laws give error-function profiles; used for drive-in and annealing.
- **Ion implantation:** dopants are ionised, accelerated (keV to MeV) and buried in the wafer; dose is controlled precisely and depth depends on energy and mass. Damage is repaired by annealing. Profiles are approximately Gaussian; channeling is avoided by tilting the wafer.

**Exam tip:** Implantation gives precise dose; diffusion gives the drive-in depth. Compare them in a table.

## Lithography
- **Photolithographic sequence:** wafer clean → oxidation or priming → photoresist spin-coat → soft bake → mask alignment → exposure (UV) → develop → hard bake → etch or implant → strip resist.
- **Mask:** chrome on quartz; contact, proximity or projection printing.
- **Electron beam lithography:** a focused electron beam writes the pattern directly; very high resolution for masks and small features, but slow.
- Resolution R = k·λ/NA and depth of focus DOF = k2·λ/NA².

## Etching
- **Wet etching:** chemical solution, isotropic, with undercutting; good selectivity.
- **Dry etching:** plasma processes (RIE, ion beam); anisotropic and high resolution; selectivity to the mask and underlying layer must be controlled.

## CVD and PVD
- **Chemical vapour deposition (CVD):** gaseous precursors react at the wafer surface, e.g., polysilicon from silane, Si3N4 from dichlorosilane and ammonia, SiO2 from TEOS, tungsten from WF6. Variants: LPCVD, PECVD (low temperature, plasma) and APCVD. Good conformality.
- **Physical vapour deposition (PVD):** sputtering or evaporation; directional, used for metals (Al, Ti, Cu). Electroplating is used for copper.

## Twin-tub fabrication sequence
- Start with an n-type substrate; grow a thick oxide; define n-well and p-well regions; implant phosphorus for the n-tub and boron for the p-tub; drive in; grow field oxide (LOCOS) with a nitride mask; gate oxidation; polysilicon deposition and patterning; n+ and p+ source/drain implants through photoresist masks; CVD oxide; contact openings; metallisation and passivation.
- The twin-tub allows independent doping of the PMOS and NMOS wells for better performance.

## Quick self-check
1. Which oxidation is faster, dry or wet? — Wet oxidation.
2. What is the main advantage of ion implantation? — Precise dose and depth control.
3. Why is LOCOS used? — To grow a thick field oxide that isolates neighbouring devices.
