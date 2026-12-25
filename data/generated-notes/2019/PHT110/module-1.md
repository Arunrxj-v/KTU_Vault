# Engineering Physics B (PHT110) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the classical physics of oscillations and waves: the damped harmonic oscillator with its three damping regimes, the quality factor and relaxation time, and the transverse wave on a stretched string. The same mathematics returns in acoustics (Module 4) and in the optical fibre (Module 5), so the derivations here are worth learning properly.

## Damped harmonic oscillator
A damped oscillator is a mass m on a spring (force constant k) moving in a medium that exerts a retarding force proportional to velocity, b dx/dt. Newton's second law gives

m d²x/dt² + b dx/dt + kx = 0  →  d²x/dt² + 2β dx/dt + ω₀²x = 0

where β = b/2m is the damping constant and ω₀ = √(k/m) is the natural angular frequency. Substituting x = e^{λt} gives λ = −β ± √(β² − ω₀²), and hence the three cases:

- **Under-damped (β < ω₀):** x = A e^{−βt} cos(ωt + φ) with ω = √(ω₀² − β²). Amplitude decays exponentially while oscillation continues.
- **Critically damped (β = ω₀):** x = (A + Bt)e^{−βt}. Fastest non-oscillatory return to equilibrium.
- **Over-damped (β > ω₀):** x = A e^{−(β−γ)t} + B e^{−(β+γ)t} with γ = √(β² − ω₀²). Slow, non-oscillatory decay.

The **quality factor** Q = ω₀/2β = ω₀τ/2, where the **relaxation time** τ = 1/β is the time for the amplitude to fall to 1/e. Since energy E ∝ A², it decays as e^{−2βt} = e^{−t/τ}.

**Tiny example:** a tuning fork of 500 Hz with Q = 7×10⁴ has τ = Q/(πf) ≈ 44.6 s, and its energy drops to 1/10 after t = τ ln 10 ≈ 102.6 s.

**Exam tip:** Q is dimensionless and high Q means slow decay. Energy decays exactly twice as fast as amplitude.

## Transverse wave on a stretched string
Consider a small element of string under tension T with mass per unit length μ. The net transverse force is T(∂²y/∂x²)dx, so Newton's law gives

T ∂²y/∂x² = μ ∂²y/∂t²  →  v = √(T/μ)

This is the standard wave equation y = f(x − vt), and the speed depends only on tension and linear density.

Three key points:

- For a string fixed at both ends of length L, the allowed frequencies are fₙ = (n/2L)√(T/μ), n = 1, 2, 3 …
- **Laws of transverse vibration:** f ∝ 1/L (length), f ∝ √T (tension), f ∝ 1/√μ (mass per unit length).
- A tuning fork or plucked string obeys these laws, which is why tightening a string raises its pitch.

**Tiny example:** for y = 0.00327 sin(72.1x − 2.72t) m, amplitude A = 0.00327 m, k = 72.1 rad/m gives λ = 2π/k ≈ 0.087 m, ω = 2.72 rad/s gives f = ω/2π ≈ 0.43 Hz, and v = ω/k ≈ 0.038 m/s.

## Quick self-check
1. What is the condition for critical damping? — β = ω₀, i.e. b = 2√(km).
2. How does energy of a damped oscillator decay in time? — As E₀e^{−t/τ}, with τ = 1/β.
3. On what does the speed of a transverse wave on a string depend? — Only on tension and linear mass density, v = √(T/μ).
