# Mechanics of Solids (ME201) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Real structures are often statically indeterminate, combine materials, and experience temperature changes. This module treats thermal stresses and compound members through equilibrium and compatibility, then develops the generalised Hooke's law and the transformation of stress and strain.

## Thermal stresses
A bar prevented from expanding develops a stress σ = −αEΔT (compressive when heated).

**Past KTU question:** A bar with α = 12×10⁻⁶/°C and E = 200 GPa is prevented from expanding while its temperature rises by 70 °C. Calculate the thermal stress.

- σ = 12×10⁻⁶ × 200×10³ N/mm² × 70 = 168 N/mm² (compressive).

**Exam tip:** If the bar is free to expand, thermal stress is zero - only restrained expansion causes stress.

## Compound bars and compatibility
For two members connected rigidly:

- Equilibrium: P₁ + P₂ = applied load (or zero, for a temperature-only problem).
- Compatibility: the total deformation of both members is equal.
- Solve the resulting simultaneous equations for the two unknown stresses.

**Past KTU question:** A bar of 800 mm length is rigidly attached at both ends A and B and loaded as shown; determine the reactions at the two ends and the change in length of each portion (E = 200 MPa).

- Compatibility: the total change in length is zero, so the elongations of the portions sum to zero.
- Equilibrium: R_A + R_B equals the applied load, with the correct signs.
- Solve the two equations for the reactions, then each portion's change in length follows from δ = P_i L_i/(A_i E).

**Past KTU question:** A steel tube (2.4 cm external, 1.8 cm internal diameter) encloses a copper rod (1.5 cm diameter), rigidly connected at both ends. At 100 °C there is no longitudinal stress. Calculate the stresses when the temperature is raised to 200 °C. Take E_steel = 210 kN/mm², E_copper = 100 kN/mm², α_steel = 11×10⁻⁶/°C and α_copper = 18×10⁻⁶/°C.

- Compatibility: α_s ΔT L + P_s L/(A_s E_s) = α_c ΔT L + P_c L/(A_c E_c), with P_s + P_c = 0.
- The copper tries to expand more, so it ends in compression and the steel in tension.

## Generalised Hooke's law
For an isotropic material:

ε_x = [σ_x − μ(σ_y + σ_z)]/E, and similarly for ε_y, ε_z; γ_xy = τ_xy/G.

- In matrix form the compliance matrix has E terms on the diagonal and −μ/E off-diagonal, with 1/G terms for shear.
- **Past KTU question:** Write the generalised Hooke's law for an anisotropic material.
- An anisotropic material has 36 elastic constants in general (21 with symmetry); an orthotropic material has 9 independent constants and three mutually perpendicular planes of symmetry.

**Past KTU question:** Distinguish between orthotropic and anisotropic materials, and write the stress and strain matrices for a 3D state of stress.

**Past KTU question:** Explain the components of the stress matrix with a suitable sketch.

**Past KTU question:** A horizontal bar of circular cross section, area 10 mm², is axially loaded with 10 kN in the x direction. Write the stress tensor for a point in the bar.

- For uniaxial loading, σ_x = P/A = 1000 N/mm², with all other normal and shear components zero.

- Normal components σ_x, σ_y, σ_z; shear components τ_xy = τ_yx, τ_yz = τ_zy, τ_zx = τ_xz.

**Exam tip:** Isotropy is a special case of orthotropy; every isotropic material is orthotropic but not the reverse.

## Volumetric strain
**Past KTU question:** Show that volumetric strain is the sum of the strains in three mutually perpendicular directions.

- e = ε_x + ε_y + ε_z = (1 − 2μ)(σ_x + σ_y + σ_z)/E.

## Principal stresses and Mohr's circle
σ₁,₂ = (σ_x + σ_y)/2 ± √[((σ_x − σ_y)/2)² + τ_xy²]; tan 2θ_p = 2τ_xy/(σ_x − σ_y); τ_max = (σ₁ − σ₂)/2.

**Past KTU question:** The principal stresses at a point are 75 MN/m² and 35 MN/m², both tensile. Find the normal, tangential and resultant stresses and the obliquity on a plane at 20° to the major principal plane.

- σ_n = σ₁cos²θ + σ₂sin²θ; τ_t = (σ₁ − σ₂) sin 2θ / 2.

**Past KTU question:** At a point in a bracket the stresses on two mutually perpendicular planes are 30 N/mm² and 10 N/mm², both tensile, with a shear stress of 10 N/mm². Using Mohr's circle, find the principal stresses, principal planes and maximum shear stress.

**Past KTU question:** Explain the analogy between stress and strain transformation.

**Exam tip:** Mohr's circle: centre at ((σ_x+σ_y)/2, 0) and radius √[((σ_x−σ_y)/2)² + τ²].

## Quick self-check
1. What causes thermal stress? - Restrained expansion or contraction.
2. How many independent constants has an orthotropic material? - Nine.
3. Give the formula for maximum shear stress. - τ_max = √[((σ_x−σ_y)/2)² + τ_xy²].
