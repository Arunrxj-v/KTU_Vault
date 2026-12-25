# Highway Pavement Design (CE467) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Pavement design depends on knowing the stresses and deflections produced by wheel loads. This module covers the classical analysis of flexible pavements (Boussinesq and Burmister), rigid slab stresses (Westergaard), and the layered-elastic and finite-element approaches used in modern design.

## Stresses in flexible pavements
**Boussinesq theory** treats the pavement as a homogeneous, isotropic, elastic half-space loaded by a circular uniformly loaded area. Important results:
- Vertical stress under the centre of a circular load of radius a and pressure q:
  **σz = q [1 - (1/(1 + (a/z)²))^(3/2)]**
- Vertical stress decreases rapidly with depth, so pressure spreads with depth.
- Assumptions: homogeneous, elastic, semi-infinite medium - not strictly true for layered pavements.

**Burmister's layered theory** treats a system of horizontal elastic layers (surface, base, subgrade) with different moduli resting on a half-space. Deflection and stresses are obtained from charts or tables for a Poisson's ratio and modulus ratio. This is the basis of modern mechanistic-empirical design.

Key points:
- Increasing the modulus ratio stiffens the upper layers and reduces subgrade stress.
- Interface conditions (bonded or slippery) matter.
- The critical strains are horizontal tensile strain at the bottom of the asphalt layer (fatigue) and vertical compressive strain at the top of the subgrade (rutting).

**Exam tip:** for numerical Boussinesq questions, substitute z and a in consistent units; show that σz falls as z increases.

## Stresses in rigid pavements
**Westergaard's equations** analyse an infinite or finite slab on a Winkler foundation (subgrade modulus k). Three load cases:
- Interior loading.
- Edge loading.
- Corner loading (highest stresses usually at the corner).

The **radius of relative stiffness**:
**l = [E h³ / (12 (1 - μ²) k)]^(1/4)**
where E = concrete modulus, h = slab thickness, μ = Poisson's ratio, k = modulus of subgrade reaction.

Key points:
- Thermal warping stresses add to load stresses (Bradbury's equations for curling).
- Maximum tensile stress occurs at the slab bottom for interior/edge loads, and top of the corner region.
- Joints are needed to control cracking from warping and shrinkage.

## Equivalent single wheel load
For multi-wheel assemblies, the ESWL is the single-wheel load giving the same maximum deflection or stress. The LCN (load classification number) and ESWL charts are used. Dual-wheel loads are closer together, causing overlapping stresses - hence the ESWL is less than the sum of the two loads.

## Layered elastic and finite-element analysis
- **KENLAYER/KENPAVE** solve multi-layer elastic systems with interface conditions.
- **Finite element methods (FEM)** model pavement as three-dimensional layers with moving loads, capturing non-linear materials and discontinuities (joints, cracks).
- Mechanistic-empirical design uses the computed critical strain with transfer functions to predict distress (e.g., IRC 37 approach).

## Quick self-check
1. State Boussinesq's assumptions.
   - Homogeneous, isotropic, elastic, semi-infinite half-space.
2. What is the radius of relative stiffness and where is it used?
   - l = [Eh³/(12(1-μ²)k)]^(1/4), used in Westergaard's rigid pavement stress analysis.
3. Which strains are critical in flexible pavement design?
   - Horizontal tensile strain at the bottom of the bituminous layer and vertical compressive strain at the subgrade top.
