# Micro Mechatronic Systems (MRT292) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Microactuators convert electrical energy into controlled mechanical motion at small scale, while microfabrication provides the processes that build both actuators and sensors. This module surveys actuation principles, typical microactuator devices, and the main silicon micromachining steps.

## Actuation principles

**Electrostatic actuation.** Force between charged plates: `F = ε A V² / (2 d²)`. Fast, low power at low frequency, but needs high voltage (tens to hundreds of volts). Used in comb drives, micromirrors and RF switches.

**Thermal actuation.** Thermal expansion or bimetal bending produces large force and displacement, but slow response and high power. Used in microgrippers and inkjet ejectors.

**Piezoelectric actuation.** Strain proportional to applied field, very fast and precise with moderate voltage. Used in micropumps, micropositioners and scanning stages.

**Magnetic actuation.** Lorentz force `F = I L × B` or magnetic attraction; good for large deflection, but difficult to integrate at small scale.

**Shape memory alloy.** Large strain from temperature-induced phase change; slow and hysteretic.

Key comparison: electrostatic actuators are the most common in MEMS because they are easiest to fabricate with standard processes; thermal actuators give the largest displacement; piezoelectric actuators give the best precision and speed.

## Typical microactuators

- **Comb drive** - interdigitated fingers produce in-plane motion proportional to `V²`.
- **Micromirror** - electrostatic torsion plate for optical switching and projection.
- **Microvalve and micropump** - diaphragm or flap structures for fluid handling.
- **Microgripper** - thermal or electrostatic jaws for handling micro-objects.
- **Micropositioning stage** - flexure-guided, often piezoelectric, for sub-micrometre motion.

## MEMS fabrication

Microfabrication borrows integrated-circuit processes and adds micromachining.

1. **Substrate preparation** - silicon wafer, cleaning and oxidation (`SiO2` growth).
2. **Photolithography** - spin resist, expose through a mask, develop; transfers patterns.
3. **Doping** - diffusion or ion implantation to create conductive regions and etch stops.
4. **Deposition** - CVD polysilicon, sputtered metals, evaporated layers, spin-on polymers.
5. **Etching** - wet chemical (isotropic or anisotropic, e.g. KOH), dry plasma, deep reactive ion etching (DRIE).
6. **Bonding and packaging** - anodic, glass frit or eutectic bonding; dicing and encapsulation.

**Bulk micromachining** removes substrate material to form membranes, cavities and beams. **Surface micromachining** builds movable structures from deposited layers on top of the wafer, with a sacrificial layer released at the end. **LIGA** uses X-ray lithography, electroplating and moulding for high-aspect-ratio metal structures.

Key points:

- Process compatibility is a major design constraint: temperature steps affect earlier layers.
- Stiction during release is a classic failure; critical-point drying or vapour release helps.
- Packaging and dicing protect delicate structures and often dominate cost.

## Quick self-check

1. Write the electrostatic force expression for a parallel-plate actuator.
Answer: `F = ε A V² / (2 d²)`, attractive between the plates.
2. What is the difference between bulk and surface micromachining?
Answer: Bulk machining removes substrate material; surface machining builds structures from deposited layers with a sacrificial release.
3. Why is photolithography central to MEMS fabrication?
Answer: It defines the two-dimensional patterns for every subsequent deposition, doping and etch step.
