# Mechanics of Solids (PCCET205) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers combined stress states and their transformations (principal stresses, Mohr's circle), columns under axial and buckling loads, and torsion of circular shafts.
## Stresses on inclined planes
For uniaxial tension σ_x, on a plane at angle θ:
- Normal stress σ = σ_x cos²θ; shear stress τ = (σ_x/2) sin 2θ.
- Maximum shear occurs at θ = 45° and equals σ_x/2.
For biaxial stresses σ_x, σ_y, add σ_y sin²θ and the shear term from any initial shear.
## Principal stresses and Mohr's circle
Principal planes carry zero shear; principal stresses are extremal normal stresses.
- 2D formulas: σ_1,2 = (σ_x + σ_y)/2 ± √[((σ_x − σ_y)/2)² + τ_xy²].
- tan 2θ_p = 2τ_xy/(σ_x − σ_y).
- Maximum shear stress τ_max = √[((σ_x − σ_y)/2)² + τ_xy²] = (σ_1 − σ_2)/2.
- Mohr's circle: centre ((σ_x + σ_y)/2, 0), radius τ_max; the circle shows normal and shear stresses on all planes.
**Exam tip:** draw Mohr's circle to check the sign of shear and the orientation of principal planes.
## Short and slender columns
- Short column: failure by crushing; stress = P/A ± My/I (direct + bending), where bending comes from eccentricity e: σ = P/A ± P e y/I.
- Kern of a section: region within which an eccentric load produces only compression everywhere (for a rectangle, a central rhombus of side b/3 × d/3).
- Slender column: buckling. Euler load P_E = π²EI/L_eff², with effective lengths L (pinned), 2L (fixed-free), 0.5L (fixed-fixed), L/√2 (fixed-pinned).
- Slenderness ratio = L_eff/r, with radius of gyration r = √(I/A).
- Euler's formula is valid only for large slenderness (elastic buckling); Rankine's formula P = σ_c A/(1 + a(L_eff/r)²) covers both crushing and buckling, with σ_c the crushing stress.
## Torsion of circular shafts
- The torsion equation: T/J = τ/r = Gθ/L.
- For a solid shaft of diameter d: J = πd⁴/32, τ_max = 16T/(πd³).
- For a hollow shaft: J = π(D⁴ − d⁴)/32.
- Power transmitted: P = 2πNT/60 (watts with T in N·m, N in rpm).
- Strain energy in torsion: U = T²L/(2GJ).
## Quick self-check
1. Maximum shear stress under uniaxial tension σ? σ/2 on 45° planes.
2. Euler load of a pinned-pinned column? π²EI/L².
3. Power transmitted by a shaft at T N·m and N rpm? P = 2πNT/60 W.
