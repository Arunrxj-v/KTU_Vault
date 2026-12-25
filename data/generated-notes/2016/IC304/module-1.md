# Discrete Time Signal Processing (IC304) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

DSP processes signals represented as sequences of numbers. This module covers discrete-time signals and systems, linear time-invariant (LTI) behaviour, convolution and difference equations, plus the concepts of sampling and stability.

## Discrete-time signals

A discrete-time signal is a sequence x[n] defined for integer n.

- Basic sequences: unit impulse δ[n], unit step u[n], exponential a^n u[n], sinusoid cos(ω_0 n + φ).
- Operations: addition, scaling, shifting x[n-k], reversal x[-n], decimation (down-sampling by M), interpolation (up-sampling by L).
- A sequence is periodic if x[n+N] = x[n]; for a sinusoid, period N exists only if ω_0/2π is rational.
- Energy: E = Σ|x[n]|²; power: P = lim (1/(2N+1)) Σ|x[n]|².

Sampling a continuous signal x_a(t) at T gives x[n] = x_a(nT). The sampling theorem requires f_s > 2 f_max; otherwise aliasing folds high frequencies to low ones, which an anti-aliasing filter prevents.

## LTI systems and convolution

A system is LTI if it satisfies superposition and time invariance. It is fully characterised by its impulse response h[n].

y[n] = x[n] * h[n] = Σ_k x[k] h[n-k]

- Convolution properties: commutative, associative, distributive.
- Cascade of systems multiplies their impulse responses through convolution (or their z-transforms).
- A system is causal if h[n] = 0 for n < 0; stable (BIBO) if Σ|h[n]| < ∞.

Worked mini-example: x = [1, 2], h = [1, 1] → y[0] = 1, y[1] = 3, y[2] = 2. The output length is L + M - 1 = 3, which is always worth checking.

## Difference equations

An LTI system is described by:

y[n] = -Σ_{k=1}^{N} a_k y[n-k] + Σ_{m=0}^{M} b_m x[n-m]

- Recursive (IIR) if any a_k ≠ 0; non-recursive (FIR) if all a_k = 0.
- The total response = zero-input (natural) response + zero-state (forced) response.
- Solve by iteration for the first samples, or by z-transform for a closed form.

**Exam tip:** For exam problems, first check initial conditions - rest is assumed only if stated.

## Quick self-check

1. What is the condition for BIBO stability in time domain? - Absolutely summable impulse response.
2. y[n] = x[n] + 0.5y[n-1] is what type of system? - Recursive IIR.
3. What causes aliasing? - Sampling below the Nyquist rate.
