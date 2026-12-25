# ELECTROMAGNETICS (EE302) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module derives the electromagnetic wave equations from Maxwell's equations and studies their solutions in free space, dielectrics and conductors. It introduces the parameters that describe attenuation, phase and power flow, and the polarisation of waves. These results form the foundation for transmission lines and antennas.

## Wave Equations from Maxwell's Equations
Taking the curl of ∇×E = −∂B/∂t and using ∇×H = J + ∂D/∂t gives ∇²E = μσ∂E/∂t + με∂²E/∂t².
- In a source-free, charge-free medium: ∇²E = με∂²E/∂t² (and similarly for H).
- The phase velocity is v = 1/√(με); in free space c = 1/√(μ0ε0) ≈ 3 × 10⁸ m/s.
- The solutions are transverse electromagnetic (TEM) waves: E, H and the direction of propagation are mutually perpendicular.

## Uniform Plane Waves
A uniform plane wave has E and H constant in magnitude and direction over a plane perpendicular to propagation.
- For propagation in +z: Ex = E0e^(−γz) and Hy = Ex/η.
- E and H are perpendicular to each other and to the direction of travel.
- E × H gives the direction of power flow.

**Exam tip:** Sketch the E–H–propagation triad for a plane wave.

## Propagation in Free Space
In free space σ = 0, ε = ε0, μ = μ0.
- γ = jβ = jω√(μ0ε0), so α = 0 and β = ω/c.
- Intrinsic impedance η0 = √(μ0/ε0) = 120π ≈ 377 Ω.
- Phase velocity vp = ω/β = c = 3 × 10⁸ m/s; the wave does not attenuate.

## Lossless and Lossy Dielectric Medium
- Lossless dielectric (σ = 0): γ = jω√(με), α = 0, β = ω√(με), η = √(μ/ε).
- Lossy dielectric (σ ≠ 0 but small): α ≈ (σ/2)√(μ/ε), β ≈ ω√(με).
- The wave attenuates as it travels; the loss tangent tan δ = σ/(ωε) measures the loss.
- Velocities and impedance become frequency dependent, causing dispersion.

## Good Conductor
In a good conductor σ ≫ ωε.
- α ≈ β ≈ √(πfμσ).
- Intrinsic impedance η ≈ (1+j)√(ωμ/2σ) = (1+j)/(σδ), i.e. a 45° phase angle.
- Phase velocity vp = ω/β = √(2ω/μσ), much slower than in free space.

## Phase Velocity and Group Velocity
- Phase velocity vp = ω/β is the speed of a single-frequency constant-phase point.
- Group velocity vg = dω/dβ is the speed of the envelope, which carries information.
- In a non-dispersive medium vp = vg; in a dispersive medium they differ.
- In a good conductor vg = 2vp.

**Exam tip:** Distinguish the two velocities by their definitions and physical meaning.

## Intrinsic Impedance
Intrinsic (wave) impedance is η = E/H = √(jωμ/(σ + jωε)) Ω.
- Free space: 377 Ω, purely real.
- Perfect dielectric: real, √(μ/ε).
- Good conductor: complex with 45° angle, so E leads H by 45°.

## Attenuation and Propagation Constants
The propagation constant γ = α + jβ, where α (Np/m) is attenuation and β (rad/m) is the phase constant.
- e^(−γz) = e^(−αz)e^(−jβz): amplitude decays as e^(−αz) and phase changes by −βz.
- General medium: α = ω√(με/2)[√(1 + (σ/ωε)²) − 1]^(1/2).
- General medium: β = ω√(με/2)[√(1 + (σ/ωε)²) + 1]^(1/2).

## Skin Effect and Skin Depth
The skin effect confines high-frequency current to the surface of a conductor.
- Skin depth δ = 1/α = √(2/(ωμσ)) = √(1/(πfμσ)) m.
- Current density falls to 1/e of its surface value at a depth δ.
- At 1 MHz in copper δ ≈ 0.066 mm, so AC resistance rises with frequency.

**Exam tip:** Know both the definition and the formula for skin depth.

## Poynting Vector and Poynting Theorem
The Poynting vector S = E × H (W/m²) gives the power flow density.
- Poynting theorem: −∮S·dS = ∂/∂t∫(½μH² + ½εE²)dv + ∫σE²dv, i.e. power entering a volume equals the rate of increase of stored energy plus ohmic loss.
- For a plane wave, the time-average power density is Pavg = ½Re(E × H*) = E0²/(2η).

## Wave Polarisation and Types
Polarisation describes the locus traced by the E vector with time at a fixed point.
- Linear polarisation: Ex and Ey in phase (or 180° out of phase).
- Circular polarisation: equal amplitudes with a 90° phase difference (right-hand or left-hand).
- Elliptical polarisation: the general case of unequal amplitudes or an arbitrary phase difference.

## Quick self-check
1. What is the intrinsic impedance of free space? → 120π ≈ 377 Ω.
2. Define skin depth. → The depth at which current density falls to 1/e of its surface value; δ = √(1/(πfμσ)).
3. What does the Poynting vector represent? → Power flow per unit area, S = E × H.
