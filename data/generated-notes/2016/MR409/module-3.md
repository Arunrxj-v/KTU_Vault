# Micro Electro Mechanical Systems (MR409) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the two patterning pillars of MEMS fabrication: lithography - photolithography in detail plus next-generation methods (EUVL, X-ray, LIGA, e-beam, ion beam) - and etching, from dry plasma and ion-beam processes through DRIE to isotropic and anisotropic wet etching.

## Photolithography process
The sequence for patterning a resist:
1. **Wafer priming and cleaning** - remove contamination, dehydrate, apply adhesion promoter (HMDS).
2. **Resist spinning** - coat a thin, uniform film (thickness depends on viscosity and spin speed).
3. **Soft bake** - drive off solvent, improve adhesion.
4. **Mask alignment and exposure** - UV light through a mask (contact, proximity or projection printing).
5. **Post-exposure treatment/bake (PEB)** - complete the photochemical reaction, reduce standing waves.
6. **Development** - dissolve exposed (positive resist) or unexposed (negative resist) regions.
7. **Descumming and post/hard baking** - remove resist residue (oxygen plasma), harden the pattern for subsequent etching.
8. **Inspection**, then etching or deposition, and finally **resist stripping** (wet solvents/acid, or oxygen plasma ashing).

- **Resists:** positive (e.g. DQN - exposed areas become soluble) and negative (e.g. SU-8 - exposed areas cross-link). Key figures of merit: sensitivity, contrast, resolution.
- **Clean room:** controlled particle class (ISO 14644-1), temperature, humidity; contamination control is critical because a single dust particle can destroy a microstructure.

**Exam tip:** Write the steps in correct order - it is the most common lithography question.

## Next-generation lithography
- **EUVL (extreme ultraviolet lithography):** wavelength 13.5 nm, reflective multilayer masks in vacuum; very high resolution but complex and costly.
- **X-ray lithography:** short wavelength, proximity printing through a thin mask, high penetration into thick resist.
- **LIGA:** deep X-ray lithography + electroplating + moulding - produces very high aspect ratio 3D structures in metal or polymer.
- **Charged particle beam lithography:** electron-beam (direct-write, highest resolution, slow, serial) and ion-beam (focused ion beam - maskless milling and deposition).

## Etching: dry and physical methods
- **Dry etching:** plasma-based removal of material.
  - **Plasma etching** - mostly chemical, isotropic unless pressure is low.
  - **Reactive ion etching (RIE)** - combines chemical reactions with ion bombardment, giving anisotropic profiles.
  - **Physical etching / ion etching (sputtering):** momentum transfer from ions - anisotropic but poor selectivity.
  - **Ion beam etching:** collimated ion beam (ion milling).
  - **DRIE (deep reactive ion etching):** the Bosch process alternates etching (SF6) and passivation (C4F8) steps, producing deep, nearly vertical trenches with high aspect ratio.

**Exam tip:** Explain anisotropy in RIE - sidewalls are passivated while the bottom is bombarded.

## Wet etching
- **Isotropic wet etching:** etches equally in all directions, giving undercut below the mask; example: HF for SiO2, the classic undercut figure.
- **Anisotropic wet etching:** the etch rate depends on crystal orientation; KOH on (100) silicon produces V-grooves bounded by slow (111) planes, with TMAH and EDP as alternatives. Etch stops also come from boron doping or electrochemical bias.
- Key parameters: etch rate, selectivity (to mask and other layers), anisotropy, uniformity.

## Quick self-check
1. What does a positive resist do on exposure? - Exposed regions become soluble and are removed in the developer.
2. Which process gives deep vertical trenches? - DRIE (Bosch process).
3. Why is KOH etching anisotropic on silicon? - Different crystal planes have different atomic bond densities, so (111) planes etch far slower than (100).
