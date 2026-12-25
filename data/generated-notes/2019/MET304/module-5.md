# Dynamics And Design Of Machinery (MET304) - Module 5
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 5 covers welded joints, including eccentrically loaded weld groups, and helical springs. It combines stress analysis of welds with the energy and strength design of springs.

## Welded joints
- Types: butt, lap, tee, corner and edge welds; fillet welds are the most common for lap and tee joints.
- AWS symbols show weld type, size, length, location and process on a drawing.
- A fillet weld throat thickness t = 0.707 s, where s is the leg size; the shear stress is τ = P/(0.707 s L) for a weld of length L.
- Butt welds carry tension/compression directly; fillet welds are designed in shear.
- Advantages over riveted joints: no holes, lower weight, continuous load path; disadvantages: residual stresses and distortion.
**Exam tip:** always use the throat area, not the leg area, for fillet welds.

## Eccentrically loaded welded bracket
- The eccentric load P produces direct shear P/A_weld plus a torsional moment M = P·e.
- Torsional shear stress at a point is τ_t = M r / J_weld, where J_weld is the polar moment of the weld group about its centroid and r is the distance from the centroid.
- The direct and torsional shear vectors are combined vectorially: τ_max = √(τ_direct² + τ_torsional² + 2τ_directτ_torsional cos θ).
- The weld size is chosen so τ_max ≤ τ_allowable.
- For a bracket welded on two sides, treat the weld lines as equal-area line elements when computing the centroid and J_u.
**Exam tip:** determine the centroid of the weld group before computing the polar moment.

## Helical springs
- Axial deflection: δ = 8WD³n/(Gd⁴), where W is axial load, D mean coil diameter, d wire diameter, n active coils and G shear modulus.
- Spring rate k = W/δ = Gd⁴/(8D³n).
- Shear stress: τ = K_w 8WD/(πd³), with Wahl factor K_w = (4C − 1)/(4C − 4) + 0.615/C and C = D/d.
- Curvature effect: the inner fibre of a coil is more highly stressed than a straight wire, which is what K_w accounts for.
- Resilience is the strain energy stored per unit volume, U = ½Wδ; surge is the wave-like axial vibration of the coils.
- Example: a railway bumper with two springs absorbing ½mv² = 1080 J over 150 mm gives 540 J per spring, so F_max = 2(540)/0.15 = 7200 N; with D = 6d and τ = 400 MPa, K_w ≈ 1.25 gives d ≈ 18.6 mm and D ≈ 111 mm.
**Exam tip:** use K_w for fatigue/strength checks, and remember that n is active coils, not total coils.

## Quick self-check
1. What is the effective throat of a fillet weld? Answer: 0.707 times the leg size.
2. Write the spring stiffness formula. Answer: k = Gd⁴/(8D³n).
3. Why is the Wahl factor used? Answer: to account for direct shear and curvature in the coil.
