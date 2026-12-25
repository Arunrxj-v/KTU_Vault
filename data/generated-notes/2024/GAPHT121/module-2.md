# Physics for Information Science (GAPHT121) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the quantum description of matter. It covers the uncertainty principle and its applications, the wave function, the Schrödinger equations, the one-dimensional box, and tunnelling - the foundation for semiconductor devices studied later.

## Uncertainty principle and conjugate observables
Position and momentum are conjugate observables: precise knowledge of one limits the other. Qualitatively, a particle is described by a spread of possible values rather than a definite trajectory.
- Statement: Δx·Δp ≥ ħ/2, where ħ = h/2π; similar relations hold for energy-time, ΔE·Δt ≥ ħ/2.
- It is a fundamental property of nature, not a limitation of instruments.
**Exam tip:** Quote the relation with ħ/2, not h, and name two conjugate pairs.

## Applications of the uncertainty principle
- **Absence of electron inside the nucleus:** confining an electron to a nucleus of size ~10^-14 m would require a momentum uncertainty so large that its energy (~tens of MeV) far exceeds that of nuclear beta-decay electrons (~1 MeV), so electrons cannot be bound inside nuclei.
- **Natural line broadening:** an excited state with lifetime Δt has energy uncertainty ΔE ≈ ħ/(2Δt), so spectral lines have a natural width.
**Exam tip:** Show the numerical argument for the first application - it is a standard exam question.

## Wave function: properties and interpretation
The state of a quantum particle is described by the wave function Ψ(x,t).
- Born interpretation: |Ψ|² dx is the probability of finding the particle in dx at time t.
- Conditions: single-valued, continuous, finite; derivative continuous where the potential is finite; normalized so ∫|Ψ|²dx = 1.
- Superposition: if Ψ₁ and Ψ₂ are solutions, so is c₁Ψ₁ + c₂Ψ₂.
**Exam tip:** Always mention normalization and the Born interpretation when asked "properties of wave function".

## Schrödinger equations
- **Time-dependent:** iħ ∂Ψ/∂t = -(ħ²/2m)∂²Ψ/∂x² + VΨ, describing how the state evolves.
- **Time-independent:** for stationary states, -(ħ²/2m)d²ψ/dx² + Vψ = Eψ, an eigenvalue equation obtained by separation Ψ(x,t) = ψ(x)e^(-iEt/ħ).
**Exam tip:** State the equation with all terms defined; deriving the time-independent form from the time-dependent one is often asked.

## Particle in a one-dimensional box
A particle of mass m confined to 0 < x < L by infinite walls.
- Boundary conditions ψ(0) = ψ(L) = 0 give ψ_n(x) = √(2/L) sin(nπx/L), n = 1, 2, 3...
- Energy eigenvalues: E_n = n²h²/(8mL²) - quantized, with a minimum zero-point energy E₁ = h²/8mL².
- Spacing between levels decreases as L grows, which is why quantization is invisible for macroscopic objects.
**Exam tip:** Derivation of E_n and normalization of ψ_n is one of the highest-yield derivations in this course.

## Quantum mechanical tunnelling
A particle can cross a potential barrier of height V₀ > E even though classically it would reflect.
- The wave function decays exponentially inside the barrier but remains nonzero; transmission probability T ≈ e^(-2κa), with κ = √(2m(V₀ - E))/ħ and barrier width a.
- Consequences: scanning tunnelling microscopy, tunnel diodes, nuclear fusion, flash memory.
**Exam tip:** Give the qualitative dependence on barrier width and height, plus two devices that exploit it.

## Quick self-check
1. **State the uncertainty relation.** Δx·Δp ≥ ħ/2.
2. **What is the ground-state energy of a particle in a box of width L?** E₁ = h²/(8mL²).
3. **Why does tunnelling probability fall as the barrier widens?** The wave function decays exponentially inside the barrier, T ≈ e^(-2κa).
