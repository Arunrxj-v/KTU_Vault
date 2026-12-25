# MECHANICS OF SOLIDS (MRT205) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the mechanical behaviour of materials, the constitutive equations of linear elasticity, and the relations among the elastic constants. It then applies these to axially loaded members, including composite sections, and to thermal stresses.

## Mechanical Properties of Materials
Key properties include strength (resistance to failure), stiffness (resistance to deformation), elasticity (recovery of shape), plasticity (permanent deformation), ductility (large strain before fracture), brittleness (little strain), toughness (energy absorbed), hardness (surface wear resistance), creep (time-dependent strain under load) and fatigue (failure under repeated stress).
Stress-strain curves:
- Ductile material (mild steel): proportional limit, yield plateau, strain hardening, ultimate point, then fracture - a large plastic region.
- Brittle material (cast iron): nearly linear to failure, no yield plateau, little reduction in area.
For materials without a clear yield point, the proof stress is the stress producing a specified permanent strain (for example 0.2%). Ductility is commonly measured by percentage elongation and percentage reduction in area.

## Constitutive Equations - Hooke's Law
For linear elastic isotropic solids in 3-D:
\(\varepsilon_x=\frac{1}{E}[\sigma_x-\nu(\sigma_y+\sigma_z)]\), with cyclic permutations; \(\gamma_{xy}=\frac{\tau_{xy}}{G}\).
- Plane stress (\(\sigma_z=0\)): \(\varepsilon_x=\frac{\sigma_x-\nu\sigma_y}{E}\), \(\varepsilon_y=\frac{\sigma_y-\nu\sigma_x}{E}\), \(\varepsilon_z=-\frac{\nu(\sigma_x+\sigma_y)}{E}\).
- Plane strain (\(\varepsilon_z=0\)): \(\sigma_z=\nu(\sigma_x+\sigma_y)\), so \(\varepsilon_x=\frac{1-\nu^2}{E}\left(\sigma_x-\frac{\nu}{1-\nu}\sigma_y\right)\).
**Exam tip:** Distinguish plane stress (thin plates) from plane strain (long bodies) - the formulas differ.

## Relations Between Elastic Constants
- \(E=2G(1+\nu)\)
- \(E=3K(1-2\nu)\)
- \(E=\frac{9KG}{3K+G}\)
- \(\nu=\frac{3K-2G}{2(3K+G)}\)
Only two constants are independent for an isotropic material. The most general anisotropic material has 21 independent constants; an orthotropic material has 9 and an isotropic material has 2.

## Axially Loaded Members
- Single material: \(\delta=\frac{PL}{AE}\).
- Composite in series: same load, deformations add.
- Composite in parallel: equal deformation, loads share by stiffness: \(P_i=P\frac{A_iE_i}{\sum AE}\).
- Find unknown reactions from equilibrium together with compatibility.

## Thermal Loading
Free thermal strain \(\varepsilon_t=\alpha\Delta T\), with zero stress if the bar is free - thermal stress exists only when expansion is restrained.
- Fully restrained prismatic bar: \(\sigma=E\alpha\Delta T\) (compressive on heating).
- Partially restrained or composite bars: combine thermal and elastic deformation through compatibility; for full restraint, \(\alpha\Delta T L-\frac{PL}{AE}=0\).

## Quick self-check
1. How many independent elastic constants has an isotropic material?
   *Two.*
2. What is the stress in a fully restrained bar heated by ΔT?
   *\(E\alpha\Delta T\), compressive.*
3. What is the difference between plane stress and plane strain?
   *Plane stress has σz=0; plane strain has εz=0.*
