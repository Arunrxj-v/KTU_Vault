# SOLID MECHANICS (RAT303) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module reviews the fundamentals of stress and strain, material behaviour, relationships between elastic constants, axial deformation of single and composite members, and thermal stresses.

## Stress, strain and their types
**Stress** is the internal resistance per unit area: normal stress \(\sigma=F/A\) (tension positive) and shear stress \(\tau=V/A\).

**Strain** is deformation per unit length: normal \(\epsilon=\delta/L\) and shear strain \(\gamma\) (change of angle).

Types: normal (tensile/compressive), shear, volumetric and thermal strain.

## Stress-strain diagram and material properties
- **Ductile material** (mild steel): proportional limit, elastic limit, yield point, ultimate strength and fracture, with a long plastic plateau.
- **Brittle material** (cast iron, concrete): almost linear behaviour up to sudden fracture with little plastic deformation.

Material properties: Young's modulus E, yield strength, ultimate strength, ductility (percentage elongation), resilience and toughness.

**Exam tip:** Practise labelling the key points of both diagrams and explaining ductile versus brittle failure.

## Relationship between elastic constants
\[
E=2G(1+\nu)=3K(1-2\nu)
\]

where E is Young's modulus, G the shear modulus, ν Poisson's ratio and K the bulk modulus. For steel, E≈200 GPa, G≈80 GPa, ν≈0.3.

## Axially loaded members - single and composite
- Single member: \(\delta=\frac{FL}{AE}\).
- Stepped/varying load: \(\delta=\sum\frac{F_iL_i}{A_iE_i}\); draw the axial force diagram first.
- **Composite bar** (parallel members sharing load): compatibility requires equal elongation,

\[
\delta=\frac{PL}{A_1E_1+A_2E_2},\qquad \sigma_i=E_i\frac{\delta}{L}
\]

so each material carries stress proportional to its modulus.

## Thermal stress and thermal strain
Free thermal strain \(\epsilon_{th}=\alpha\Delta T\), free expansion \(\delta_{th}=\alpha\Delta TL\).

If expansion is fully constrained, \(\sigma=E\alpha\Delta T\) (tensile on cooling, compressive on heating).

For composite members, compatibility - equal total deformation - gives

\[
\delta=\alpha_1\Delta TL-\frac{FL}{A_1E_1}=\alpha_2\Delta TL-\frac{FL}{A_2E_2}
\]

which is solved for the common internal force F.

**Exam tip:** Always write the compatibility condition (equal total deformation) before applying equilibrium in composite or thermal problems.

## Quick self-check
1. Relation between E, G and ν? → \(E=2G(1+\nu)\).
2. Thermal stress in a fully constrained bar? → \(\sigma=E\alpha\Delta T\).
3. Elongation of a two-material composite bar? → \(PL/(A_1E_1+A_2E_2)\).
