# Mechanics of Solids (ME201) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Mechanics of solids studies how solid bodies deform and resist loads. This module covers the basic concepts of stress and strain, the elastic constants, the tensile behaviour of materials, and the axial deformation of prismatic and non-prismatic members.

## Stress, strain and elastic constants
- Normal stress σ = P/A and shear stress τ = V/A.
- Longitudinal strain ε = δ/L; shear strain γ = deformation / height.
- Hooke's law: σ = Eε and τ = Gγ.
- Poisson's ratio μ = lateral strain / longitudinal strain (0 to 0.5).
- Relations: G = E/[2(1+μ)], K = E/[3(1−2μ)].

Example: for steel with E = 200 GPa and μ = 0.3, G ≈ 76.9 GPa and K ≈ 166.7 GPa.

**Exam tip:** Volumetric strain e = ε_x + ε_y + ε_z = (σ_x + σ_y + σ_z)(1 − 2μ)/E.

## Stress-strain behaviour of ductile materials
**Past KTU question:** Draw the stress-strain diagram for a ductile material under tension and mark the salient points.

- Proportional limit: stress is proportional to strain, with slope E.
- Yield point: a sudden increase in strain at nearly constant stress (upper and lower yield points for mild steel).
- Ultimate tensile strength: the maximum nominal stress.
- Fracture: after necking, the specimen ruptures.
- Ductile materials show large plastic strain; brittle materials such as cast iron fracture with little deformation.

**Exam tip:** Necking starts at the ultimate strength, not at fracture.

## Axial elongation of members
For a prismatic bar, δ = PL/(AE). For several segments, δ = Σ P_i L_i/(A_i E_i).

**Past KTU question:** A member PQRS is subjected to axial loads; calculate (i) the force P necessary for equilibrium and (ii) the total elongation. Take E = 210 GPa.

- Draw the free-body diagram and apply ΣF = 0 to find P.
- Find the internal force in each segment, then sum the segment elongations.

**Past KTU question:** Derive the expression for the elongation of a uniformly tapering circular rod.

- With diameter varying linearly from d₁ to d₂ over length L, δ = 4PL/(πE d₁ d₂).

**Past KTU question:** A circular bar 1000 mm long and 30 mm diameter has a 10 mm bore for 400 mm from one end. Find its extension under a 30 kN axial pull (E = 2×10⁵ N/mm²).

- Treat it as two segments of different area and add their elongations.

**Past KTU question:** A bar made of sections with different diameters is subjected to various forces; determine the force P for equilibrium and the total elongation (E = 2.02×10⁵ N/mm²).

- Use the same segment method, keeping the sign of each internal force consistent.

**Past KTU question:** A 1.5 m bar has 40 mm diameter for 1 m and tapers from 40 mm to 20 mm over the last 0.5 m. Determine the axial load for an elongation of 0.8488 mm (E = 200 GPa).

- Add the uniform part PL₁/(A₁E) and the tapered part 4PL₂/(πE d₁ d₂).

**Exam tip:** Keep N, mm and N/mm² together - mixing metres with MPa is the most common arithmetic error.

## Elastic constants from a tension test
**Past KTU question:** A 20 mm diameter bar under a 50 kN pull extends 0.1 mm over a 200 mm gauge length while its diameter changes by 0.0035 mm. Calculate Poisson's ratio, the modulus of elasticity and the bulk modulus.

- ε_long = 0.1/200; ε_lat = 0.0035/20; μ = ε_lat/ε_long.
- E = σ/ε_long with σ = P/A; K = E/[3(1 − 2μ)].

**Past KTU question:** A 30 mm diameter bar under a 60 kN pull extends 0.9 mm over 200 mm with a diameter change of 0.0039 mm. Determine Young's modulus, rigidity modulus and Poisson's ratio.

- Same procedure; then G = E/[2(1 + μ)].

## Riveted joints
**Past KTU question:** For a riveted joint under load P, calculate the normal stress in the plate, the shear and bearing stresses in the rivet, and the maximum safe load given permissible stresses.

- Tearing of the plate: σ = P/[(w − n d)t].
- Shearing of rivets: τ = P/(n π d²/4).
- Bearing: σ_b = P/(n d t).
- The safe load is the least of the three capacities.

## Quick self-check
1. Relation between E, G and K? - E = 9KG/(3K + G).
2. Why does a tapered bar stretch less than a uniform bar of the same mean area? - The harmonic-type area variation in the exact formula gives a smaller extension than the arithmetic mean area would suggest.
3. Where does necking begin on the stress-strain curve? - At the ultimate tensile strength.
