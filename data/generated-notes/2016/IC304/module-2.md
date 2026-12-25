# Discrete Time Signal Processing (IC304) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

The z-transform is the discrete counterpart of the Laplace transform and the main tool for analysing LTI systems. This module covers its definition, region of convergence, inverse transform, and the system function with poles and zeros.

## Definition and region of convergence

X(z) = Σ_{n=-∞}^{∞} x[n] z^{-n}, with z a complex variable.

The region of convergence (ROC) is the set of z for which the sum converges; it matters as much as the expression itself.

- Right-sided sequence: ROC outside the outermost pole (|z| > r).
- Left-sided: inside the innermost pole.
- Two-sided: an annulus.
- Finite-length: the whole plane except possibly 0 or ∞.

Pairs: δ[n] → 1; u[n] → 1/(1-z^{-1}) for |z|>1; a^n u[n] → 1/(1-az^{-1}) for |z|>|a|.

Properties: linearity, time shift (z^{-k}), scaling by a^n (z/a), differentiation, convolution (product of transforms).

## Inverse z-transform

Three standard methods:

1. **Partial fractions:** expand X(z)/z, then use standard pairs - fastest for rational X(z).
2. **Power series/long division:** gives the sequence term by term - good for checking early samples.
3. **Residues:** x[n] = Σ residues of X(z) z^{n-1} at poles inside the ROC.

Example: X(z) = 1/(1 - 0.5z^{-1}) with ROC |z| > 0.5 → x[n] = 0.5^n u[n].

## System function

H(z) = Y(z)/X(z) = (Σ b_m z^{-m})/(1 + Σ a_k z^{-k}) = K · Π(z - z_i)/Π(z - p_j)

- Zeros z_i: roots of numerator; poles p_j: roots of denominator.
- Frequency response: H(e^{jω}) = H(z) evaluated on the unit circle; magnitude and phase can be read from a pole-zero plot (|H| = product of distances to zeros / product of distances to poles).
- Stability for causal systems: all poles inside the unit circle.
- All-pass systems have poles and zeros mirror-imaged about the unit circle; minimum-phase systems have all zeros inside too.

**Exam tip:** Draw the pole-zero plot and mark the unit circle - many questions are answered directly from it.

## Quick self-check

1. ROC for a causal sequence? - Outside the outermost pole, including ∞.
2. Stability condition in z-plane? - All poles strictly inside |z| = 1.
3. What is H(e^{jω})? - The frequency response from H(z) on the unit circle.
