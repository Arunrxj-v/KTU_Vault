# MECHANICS OF SOLIDS (MET201) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces stresses and strains in deformable bodies, the elastic constants and the stress-strain diagram. It develops deformation analysis for axially loaded members, including composite sections and thermal effects, using equilibrium, compatibility and the principle of superposition.

## Types of External Loads and Stresses
Loads may be normal (axial), shear, bending or bearing. The corresponding stresses are:
- Normal stress \(\sigma=P/A\)
- Shear stress \(\tau=V/A\)
- Bearing stress \(\sigma_b=P/A_{projected}\)
- Bending stress from a moment, handled later by the flexure formula.
Strains are linear (\(\varepsilon=\Delta L/L\)) and shear (\(\gamma\), the change of a right angle).

## Hooke's Law and Stress-Strain Diagrams
Within the proportional limit \(\sigma=E\varepsilon\), where E is Young's modulus.
- Mild steel diagram: proportional limit, elastic limit, upper and lower yield points, ultimate strength, fracture - a ductile material with a long plastic region.
- Brittle materials (cast iron, concrete) show little plastic deformation and fail suddenly.
- Isotropy: same properties in every direction; orthotropy: different properties along three orthogonal axes; anisotropy: direction-dependent in general.

## Elastic Constants and Poisson's Ratio
- \(E\) (Young's modulus), \(G\) (rigidity or shear modulus), \(K\) (bulk modulus), \(\nu\) (Poisson's ratio, lateral strain per unit longitudinal strain).
- Relations: \(G=\frac{E}{2(1+\nu)}\), \(K=\frac{E}{3(1-2\nu)}\), \(E=\frac{9KG}{3K+G}\).
- For most metals \(\nu\approx0.25-0.35\); \(\nu=0.5\) corresponds to an incompressible material.

## Deformation in Axially Loaded Bars
- Uniform section: \(\delta=\frac{PL}{AE}\).
- Varying section: \(\delta=\sum\frac{P_iL_i}{A_iE_i}=\int\frac{P\,dx}{AE}\).
- Dissimilar materials in series carry the same load and their deformations add.
- Materials in parallel share the load and have equal deformation (compatibility).
- Principle of superposition: for linear elasticity the effect of several loads is the sum of their separate effects.
**Exam tip:** Draw the axial force diagram first - the load in a segment is not always the applied load.

## Thermal Effects
Thermal strain is \(\varepsilon_t=\alpha\Delta T\), and free expansion is \(\delta_t=\alpha\Delta T L\) with no stress.
- Fully constrained bar: \(\sigma=-E\alpha\Delta T\) (compressive when heated).
- Composite bars: the thermal deformation is partly restrained, so compatibility \(\delta_t=\delta_{mechanical}\) gives the unknown force. For a bar held between rigid supports, \(P=E\alpha\Delta T\,A\) if fully constrained.

## Quick self-check
1. What is the relation between E, G and ν?
   *\(G=E/(2(1+\nu))\).*
2. What is the deformation of a uniform bar under axial load?
   *\(PL/AE\).*
3. What stress develops in a fully constrained bar heated by ΔT?
   *\(E\alpha\Delta T\), compressive.*
