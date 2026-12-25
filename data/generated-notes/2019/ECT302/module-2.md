# ELECTROMAGNETICS (ECT302) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Maxwell's equations unify the laws of electricity and magnetism and predict electromagnetic waves. This module derives them from the fundamental laws and then applies them to the boundary conditions between media. The remainder solves the wave equation for plane waves in a perfect dielectric, a lossy medium and a good conductor, defines skin depth, and finishes with wave polarization.

## Maxwell's Equations from Fundamental Laws
Starting from the experimental laws and adding the displacement current:

1. Gauss's law (electric): ∮ D·dS = Qenc → ∇·D = ρv
2. Gauss's law (magnetic): ∮ B·dS = 0 → ∇·B = 0
3. Faraday's law: ∮ E·dl = −dΦ/dt → ∇×E = −∂B/∂t
4. Ampere-Maxwell law: ∮ H·dl = I + dΨe/dt → ∇×H = J + ∂D/∂t

Maxwell's insight was the displacement-current term ∂D/∂t: without it the laws contradict charge conservation; with it, taking the divergence of Ampere's law yields the continuity equation ∇·J = −∂ρv/∂t.

**Exam tip:** Be ready to *derive* the continuity equation from Ampere's law - a frequent 9-mark question.

## Boundary Conditions
Apply the integral laws to a pillbox and a small loop at the interface:

- **Normal electric field:** D1n − D2n = ρs (zero if there is no surface charge).
- **Tangential electric field:** E1t = E2t (continuous).
- **Normal magnetic field:** B1n = B2n (continuous).
- **Tangential magnetic field:** H1t − H2t = Js (zero at a perfect dielectric interface; for a perfect conductor H1t = Js and the fields inside are zero).

For a perfect conductor: Et = 0, Dn = ρs, Bn = 0 at the surface, and Ht = Js.

## Solution to the Wave Equation
In a source-free, linear, homogeneous medium, take the curl of Faraday's law and substitute Ampere's law:

∇²E = με ∂²E/∂t²

with wave velocity v = 1/√(με) (= c = 3 × 10⁸ m/s in free space). In phasor form ∇²E + k²E = 0 where k = ω√(με).

## Plane Wave in a Perfect Dielectric
A plane wave with E = E0 e^(−jkz) ax propagates along z. Then:

- η = √(μ/ε) is the intrinsic impedance (377 Ω in free space) and H = (1/η) az × E.
- E, H and the propagation direction are mutually perpendicular - a TEM wave.
- v = 1/√(με) = ω/β, λ = 2π/β, and there is no attenuation (α = 0).

## Plane Wave in a Lossy Medium
For σ ≠ 0 use the complex propagation constant γ = α + jβ = √(jωμ(σ + jωε)).

- α is the attenuation constant (Np/m) and β the phase constant (rad/m).
- The intrinsic impedance becomes complex, η = √(jωμ/(σ + jωε)), so E and H are no longer in phase.
- The loss tangent tan δ = σ/(ωε) classifies the medium: low-loss if σ ≪ ωε, good conductor if σ ≫ ωε.

**Exam tip:** For a low-loss dielectric α ≈ (σ/2)√(μ/ε) and β ≈ ω√(με); for a good conductor α ≈ β ≈ √(πfμσ).

## Plane Wave in a Good Conductor and Skin Depth
In a good conductor the wave decays quickly. The skin depth is the distance over which the amplitude falls to 1/e:

δ = 1/α = 1/√(πfμσ)

- At 1 MHz in copper δ ≈ 66 µm, so current crowds near the surface - the reason AC resistance rises with √f.
- The surface resistance Rs = 1/(σδ) determines conduction loss.
- The intrinsic impedance is η ≈ (1 + j)/(σδ), giving a 45° phase between E and H.

**Exam tip:** Quote δ = √(2/(ωμσ)) and note that it decreases with frequency - a classic question.

## Polarization of Waves
Polarization describes the path traced by the tip of E over time at a fixed point:

- **Linear:** Ex and Ey in phase (or 180° apart).
- **Circular:** equal amplitudes and a 90° phase difference.
- **Elliptical:** the general case - unequal amplitudes or an arbitrary phase difference.

The axial ratio (major/minor axis) measures how far the ellipse is from circular, and the rotation sense (left-hand/right-hand) depends on the sign of the phase difference.

## Quick self-check
1. *Why was the displacement-current term necessary?* - Without it Ampere's law would violate charge conservation (∇·J + ∂ρ/∂t = 0).
2. *What is continuous across a dielectric interface?* - Tangential E and normal B (and normal D and tangential H when there is no surface charge or current).
3. *Define skin depth.* - The distance at which a travelling wave's amplitude decays to 1/e, δ = 1/α.
