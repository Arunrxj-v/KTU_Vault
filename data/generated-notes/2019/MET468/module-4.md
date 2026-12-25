# Additive Manufacturing (MET468) - Module 4
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
Build success depends on material choice, process parameters, orientation and supports. This module covers AM materials, the role of support structures, part orientation and post-processing.

## Materials in Additive Manufacturing
- Polymers: PLA, ABS, PETG, nylon, photopolymer resins, TPU.
- Metals: stainless steel, aluminium, titanium, Inconel, copper; require powder or wire.
- Ceramics and composites: short-fibre and continuous-fibre reinforcement.
- Material form matters: filament, powder, resin, sheet or wire.
- Key properties: flowability, particle size distribution (powder), viscosity (resin), shrinkage.
**Past KTU question:** Explain materials used in additive manufacturing.
**Exam tip:** Match material to process: powder → SLS/SLM, filament → FDM, resin → SLA.

## Support Structures
**Definition.** Temporary structures that hold overhangs and anchor the part during building.
- Required when the overhang angle exceeds the printable limit (often about 45 degrees from vertical in FDM).
- Types: breakaway, soluble, powder support (SLS), lattice supports.
- They add material, time and post-processing, and can damage the surface when removed.
**Past KTU question:** What is the role of support structures in additive manufacturing?
**Exam tip:** Explain both the geometric role (overhangs) and the thermal role (heat dissipation, distortion control).

## Part Orientation
**Definition.** The choice of build direction for the part on the platform.
- Affects support volume, build height, surface quality, anisotropy and strength.
- Rule of thumb: place the largest flat face on the bed, keep critical surfaces vertical, minimise supports.
- Some orientations need a trade-off between accuracy and strength.
**Past KTU question:** Discuss the role of part orientation in additive manufacturing.
**Exam tip:** Give a decision table: criterion → preferred orientation.

## Process Variables
- FDM: nozzle temperature, bed temperature, layer height, extrusion width, speed, infill.
- SLS: laser power, scan speed, hatch spacing, layer thickness, powder bed temperature, particle size.
- SLA: exposure time, layer thickness, resin viscosity, post-cure.
- Metal AM: laser power, scan speed, powder feed rate, atmosphere.
**Past KTU question:** What are the process variables in SLS?
**Exam tip:** Group variables as energy input, material, and build geometry.

## Post-Processing
- Support removal, powder removal, washing and curing.
- Surface finishing: sanding, polishing, machining, bead blasting, coating.
- Heat treatment (stress relief, HIP) and infiltration for density.
- Testing and inspection (dimensional, destructive, NDT).
**Exam tip:** Post-processing often determines final accuracy - do not stop at the build.

## Quick self-check
1. Which material form suits FDM? → Filament.
2. Why do overhangs need supports? → Unsupported material would sag or fail during building.
3. Name two SLS process variables. → Laser power and scan speed.
