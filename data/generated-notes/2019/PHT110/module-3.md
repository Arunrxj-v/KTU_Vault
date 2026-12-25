# Engineering Physics B (PHT110) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from classical waves to quantum mechanics: the Schrödinger equations, the particle in a box, the de Broglie relation and the uncertainty principle, and finally the classification of nanomaterials by quantum confinement.

## Schrödinger equations
The time-dependent Schrödinger equation describes how a wavefunction Ψ(x, t) evolves:

iℏ ∂Ψ/∂t = ĤΨ,  with Ĥ = −(ℏ²/2m) ∂²/∂x² + V(x)

For a stationary state Ψ = ψ(x)e^{−iEt/ℏ}, substituting and cancelling the time factor gives the time-independent equation:

−(ℏ²/2m) d²ψ/dx² + Vψ = Eψ  →  d²ψ/dx² + (2m/ℏ²)(E − V)ψ = 0

Key points: ψ is complex and |ψ|² gives probability density; E is the allowed energy eigenvalue; boundary conditions (ψ continuous, normalisable) select quantised energies.

**Exam tip:** derivations start from the de Broglie plane wave ψ = Ae^{i(kx−ωt)} with p = ℏk and E = ℏω.

## Particle in a one-dimensional box
For an electron confined in 0 < x < L with infinite walls, ψ = 0 at the walls and

ψₙ = √(2/L) sin(nπx/L),  Eₙ = n²h²/(8mL²)

**Tiny example:** for L = 2 Å, E₁ = h²/(8mL²) = 9.40 eV, so E₂ = 4E₁ = 37.6 eV.

Key points: energy is quantised; the lowest state has E₁ > 0 (zero-point energy); level spacing grows as n² and shrinks as L grows.

## de Broglie wavelength and uncertainty principle
Every particle has λ = h/p. For kinetic energy K, p = √(2mK), so λ = h/√(2mK).

**Tiny example:** an electron of 15 eV has λ = 6.63×10⁻³⁴/√(2 × 9.11×10⁻³¹ × 15 × 1.6×10⁻¹⁹) ≈ 3.17×10⁻¹⁰ m ≈ 0.32 nm.

Heisenberg's uncertainty principle states ΔxΔp ≥ ℏ/2 (and ΔEΔt ≥ ℏ/2). Applied to an excited atom with lifetime Δt, it gives natural line broadening: ΔE ≥ ℏ/(2Δt), so Δν ≈ 1/(2πΔt). Shorter-lived states give broader spectral lines.

## Nanomaterials by dimensionality
Quantum confinement is classified by the number of dimensions in which electrons are free to move:

- **0D – quantum dots:** confined in all three directions; discrete, atom-like levels, size-tunable emission.
- **1D – nanowires / nanotubes:** free along one axis; quantised transverse sub-bands.
- **2D – nanosheets / thin films:** free in a plane; quantum-well behaviour normal to it.
- **3D – bulk:** no confinement, continuous bands.

The surface-to-volume ratio scales as 1/d for a particle of size d, so nanoscale materials have a large fraction of atoms at the surface, which strongly affects reactivity, melting point and optical properties.

## Quick self-check
1. What boundary conditions give the box energies? — ψ = 0 at both walls, allowing ψ = sin(nπx/L).
2. What is the minimum uncertainty product? — ΔxΔp ≥ ℏ/2.
3. Why do quantum dots emit at tunable colours? — Confinement energies depend on dot size, so the band gap can be tuned by diameter.
