# Mechanics of Solids (PCMET302) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers combined stress states and column stability: stress transformation on inclined planes, principal stresses and Mohr's circle, followed by Euler and Rankine buckling of long columns.

## Stresses on inclined planes
For uniaxial tension σ along x, the normal and shear stresses on a plane inclined at θ to the x-axis are σn = σ cos²θ and τ = σ sinθ cosθ = (σ/2) sin2θ. For biaxial stress σx, σy the normal stress is σn = (σx + σy)/2 + ((σx − σy)/2)cos2θ and the shear is τ = −((σx − σy)/2)sin2θ. With shear τxy present, add τxy sin2θ to σn and τxy cos2θ to τ. These transformations are the equations of Mohr's circle.

**Exam tip:** Measure θ from a clearly stated reference; an ambiguous angle convention causes factor-of-two errors.

## Principal planes and stresses
Principal planes carry zero shear; their stresses are the principal stresses:
σ1,2 = (σx + σy)/2 ± √(((σx − σy)/2)² + τxy²),
with orientation θp = ½ tan⁻¹[2τxy/(σx − σy)].
The maximum shear stress is τmax = √(((σx − σy)/2)² + τxy²) = (σ1 − σ2)/2, on planes at 45° to the principal planes. For uniaxial tension the principal stresses are σ and 0, and τmax = σ/2 at 45°.

**Exam tip:** Compute σ1, σ2 first, then check with the invariant σx + σy = σ1 + σ2.

## Mohr's circle
Plot point X = (σx, τxy) and Y = (σy, −τxy); the circle through them has centre C = ((σx + σy)/2, 0) and radius R = √(((σx − σy)/2)² + τxy²). The horizontal intercepts are σ1 and σ2, the top and bottom give τmax, and rotating a plane by θ corresponds to rotating on the circle by 2θ. The construction gives both magnitudes and orientations.

**Exam tip:** Sketch Mohr's circle to scale and label X, Y, C, σ1 and σ2; it is fast and self-checking.

## Buckling of columns
A long slender column under axial compression fails by buckling, not crushing. Euler's load is Pcr = π²EI/Le², where the effective length Le depends on end conditions: both ends hinged Le = L; both fixed Le = 0.5L; one fixed, one free Le = 2L; one fixed, one hinged Le = L/√2. For both ends hinged, the governing equation EI y″ = −Py gives y = A sin(kx) + B cos(kx) with k = √(P/EI); boundary conditions y(0) = y(L) = 0 give sin(kL) = 0, so kL = π and Pcr = π²EI/L².

Rankine's formula covers short and intermediate columns: 1/Pcr = 1/Pe + 1/Pc, or Pcr = σcA/[1 + a(L/k)²] with a = σc/(π²E), where σc is crushing stress, k the radius of gyration and L/k the slenderness ratio. Euler applies at large slenderness; Rankine gives a smoother transition.

**Exam tip:** State Le for each end condition; the factor (Le/L)² can change Pcr by 16 between hinged-hinged and fixed-free.

## Quick self-check
1. What is the maximum shear stress in uniaxial tension? σ/2, at 45°.
2. What does the radius of Mohr's circle represent? The maximum shear stress.
3. What is Euler's load for a fixed-free column? π²EI/(4L²), since Le = 2L.
