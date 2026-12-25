# Dynamics And Design Of Machinery (MET304) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 3 extends vibration analysis to two-degree-of-freedom systems and introduces stress concentration in machine elements. It shows how eigenvalue methods give natural frequencies and mode shapes, and how geometry controls local stress.

## Two-degree-of-freedom systems
- Equations of motion for masses m₁, m₂ with springs k₁, k₂, k₃: m₁ẍ₁ + (k₁ + k₂)x₁ − k₂x₂ = 0 and m₂ẍ₂ − k₂x₁ + (k₂ + k₃)x₂ = 0.
- Assume harmonic motion x = X sin ωt; the determinant of the coefficient matrix must vanish, giving the frequency equation.
- For equal masses m and a symmetric system with matrix [[2k, −k], [−k, 2k]], the eigenvalues are ω₁² = k/m and ω₂² = 3k/m.
- Mode shapes: [1, 1] for the first mode (masses move together) and [1, −1] for the second (masses move oppositely).
- Example: with m = 10 kg and k = 2 kN/mm = 2×10⁶ N/m, ω₁ = √(2×10⁶/10) = 447 rad/s and ω₂ = √(3 × 2×10⁶/10) = 775 rad/s.
**Exam tip:** always state the mode shape vector with the frequency.

## Stress concentration
- Stress concentration factor K_t = σ_max/σ_nominal, where the nominal stress is based on the net or gross section as defined.
- It arises at holes, notches, fillets, keyways and abrupt section changes; K_t depends on geometry and loading, and about 3 at a small circular hole in an infinite plate under tension.
- Reduction methods: generous fillet radii, gradual section changes, remove material at transition regions, place holes away from maximum stress, and improve surface finish.
- In fatigue design the effective factor K_f = 1 + q(K_t − 1), where q is the notch sensitivity.
- Example: a stepped rod in tension has σ_nom = P/A at the small section, and σ_max = K_t σ_nom at the fillet.
**Exam tip:** distinguish the theoretical K_t from the fatigue-effective K_f.

## Generalisation to multi-DOF systems
- For N degrees of freedom the equations are [M]{ẍ} + [K]{x} = 0; solving det([K] − ω²[M]) = 0 gives N natural frequencies.
- Mode shapes are orthogonal, so the response can be decomposed into independent modal coordinates.
**Exam tip:** state the eigenvalue problem before expanding the determinant.

## Quick self-check
1. What is a mode shape? Answer: the relative displacement pattern of the masses at a natural frequency.
2. Define stress concentration factor. Answer: K_t = σ_max/σ_nominal.
3. How can stress concentration be reduced? Answer: by using generous fillets and gradual section changes.
