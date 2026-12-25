# Probability (MAT204) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats random processes - collections of random variables indexed by time - covering their classification, the second-order descriptions (autocorrelation and autocovariance), their frequency-domain counterpart the power spectral density, and the idealised case of white noise.

## Classification of Random Processes
A random process X(t) (or X(n)) is a family {X(t, ω)} of random variables indexed by time.
- **Discrete-time vs continuous-time**, depending on the index set.
- **Discrete-state vs continuous-state**, depending on the values X takes.
- **Stationary:** strict-sense if finite-dimensional distributions are time-invariant; wide-sense (WSS) if the mean is constant and the autocorrelation depends only on the time difference.
- **Markov:** future depends on the present only, not the past.
- **Ergodic:** time averages equal ensemble averages.
- **Independent increments / processes:** e.g. Poisson process, random walk, Gaussian process, Bernoulli process.

## Autocorrelation & Auto-covariance
For a (wide-sense stationary) process:
- **Autocorrelation** R_XX(τ) = E[X(t) X(t + τ)].
- **Autocovariance** C_XX(τ) = R_XX(τ) − μ², where μ = E[X].
- Properties: R_XX(0) = E[X²] ≥ |R_XX(τ)| (for processes with no periodic component), R_XX(−τ) = R_XX(τ) (even), and C_XX(0) = variance.
- The correlation coefficient ρ(τ) = C_XX(τ)/C_XX(0) lies between −1 and 1.
- Cross-correlation R_XY(τ) = E[X(t) Y(t + τ)] describes two processes jointly.

**Exam tip:** For X(t) = A cos(ωt + θ) with θ uniform, R_XX(τ) = (A²/2) cos ωτ - a standard derivation.

## Power Spectral Density (PSD)
The PSD S_XX(ω) is the Fourier transform of the autocorrelation (Wiener-Khinchin theorem):
**S_XX(ω) = ∫_{−∞}^{∞} R_XX(τ) e^{−iωτ} dτ**, with inverse R_XX(τ) = (1/2π) ∫ S_XX(ω) e^{iωτ} dω.
- S_XX(ω) ≥ 0, real and even for real WSS processes.
- It gives the distribution of average power over frequency; the average power is (1/2π)∫ S_XX(ω) dω = R_XX(0).
- Units: power per unit frequency (e.g. V²/Hz).
- For input X through an LTI system with transfer H(ω), S_YY(ω) = |H(ω)|² S_XX(ω).

## White Noise
White noise is an idealised WSS process whose PSD is constant over all frequencies: S(ω) = N₀/2 (or N₀). Its autocorrelation is the impulse R(τ) = (N₀/2) δ(τ): values at different times are uncorrelated. It has infinite power and variance, so it is a mathematical idealisation; band-limited white noise and discrete-time white noise are practical versions. It is the standard input model in signal processing and control.

## Quick self-check
1. *What defines a wide-sense stationary process?* - Constant mean and autocorrelation depending only on the time lag.
2. *How are PSD and autocorrelation related?* - They form a Fourier transform pair (Wiener-Khinchin theorem).
3. *What is the autocorrelation of white noise?* - A delta function scaled by the PSD level.
