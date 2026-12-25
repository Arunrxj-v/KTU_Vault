# Material Science (EE206) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the atomic foundation of material science: how atoms are structured, how they bond into solids, and how crystalline geometry is described using lattices, Miller indices and coordination numbers. It then connects real crystals (with defects) to the mechanical properties engineers measure, ending with the stress-strain description of material behaviour.

## Atomic structure and bonding
Rutherford's model proposed a small, dense, positively charged nucleus with electrons around it; Bohr refined this by allowing electrons only in quantised energy shells.
- Primary bonds: ionic (electron transfer, e.g. NaCl), covalent (shared electrons, e.g. diamond), metallic (delocalised electron sea).
- Secondary bonds are weak van der Waals/dipole forces.
- Bond type strongly controls melting point, hardness, conductivity and ductility.
**Exam tip:** Compare ionic, covalent and metallic bonding in a table - a classic 3-mark question.

## Types of solids
- Crystalline solids show long-range periodic order (metals, ceramics, ice).
- Amorphous solids show only short-range order and no sharp melting point (glass, rubber).
- Single crystals are anisotropic; polycrystalline aggregates are usually quasi-isotropic.

## Crystal systems and Bravais lattices
A unit cell is described by edge lengths a, b, c and interaxial angles alpha, beta, gamma. There are 7 crystal systems (cubic, tetragonal, orthorhombic, monoclinic, triclinic, hexagonal, rhombohedral) and 14 Bravais lattices. Cubic examples: simple cubic (SC, e.g. polonium), body-centred cubic (BCC, e.g. iron alpha), face-centred cubic (FCC, e.g. copper).

## Miller indices
Algorithm: note the intercepts of the plane on the axes, take reciprocals, clear fractions, and enclose as (h k l).
- Cubic plane spacing: 1/d^2 = (h^2 + k^2 + l^2) / a^2.
- Directions are written [h k l]; families are {h k l}.
**Exam tip:** Be ready to sketch (110), (111) and (100) planes and calculate d for a given a.

## Coordination number
Coordination number (CN) is the count of nearest neighbours.
- SC: CN 6, packing factor 0.52.
- BCC: CN 8, packing factor 0.68.
- FCC and HCP: CN 12, packing factor 0.74 (closest packing).

## Crystal defects
- Point defects: vacancy, self-interstitial, substitutional impurity, Schottky (missing anion-cation pair) and Frenkel (displaced ion to interstitial) defects.
- Line defects: edge and screw dislocations.
- Planar defects: grain boundaries, twin boundaries, stacking faults.
- Volume defects: voids, inclusions, precipitates.
**Exam tip:** Point defects affect electrical/optical properties; dislocations govern deformation and strengthening.

## Determination of crystal structure
- X-ray diffraction uses Bragg's law: n * lambda = 2 d sin(theta). Powder photographs give d-spacings, from which lattice type and lattice constant are indexed.
- Electron diffraction uses much shorter wavelengths, so it suits thin films and fine-grained materials (selected area diffraction in TEM).

## Mechanical properties
- Elasticity: recovery of shape after load removal. Plasticity: permanent deformation.
- Toughness: energy absorbed before fracture; resilience: elastic energy stored.
- Tensile strength, ductility (percent elongation), malleability (formability in compression), brittleness (little plastic deformation).
- Hardness (scratch/indent resistance), fatigue (failure under repeated load), creep (time-dependent deformation at high temperature), wear resistance (material loss from rubbing).
- Isotropy: properties the same in all directions; anisotropy: direction-dependent (common in single crystals, wood).

## Poisson's ratio and stress-strain relation
Poisson's ratio nu = -(lateral strain)/(longitudinal strain); typical metals 0.25-0.35, theoretical maximum 0.5.

Engineering stress sigma = F/A0 and engineering strain epsilon = (L - L0)/L0, with Hooke's law sigma = E * epsilon in the elastic region. Past the yield point, the curve shows strain hardening up to the ultimate tensile strength, then necking and fracture. True stress uses the instantaneous area (sigma_t = F/A) and true strain is epsilon_t = ln(L/L0); true curves keep rising even after engineering UTS.

## Quick self-check
1. State Bragg's law. - n * lambda = 2 d sin(theta).
2. What is the coordination number of FCC? - 12.
3. Define Poisson's ratio. - Negative of lateral strain divided by longitudinal strain.
