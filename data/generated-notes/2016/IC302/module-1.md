# Control Engineering - II (IC302) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Control Engineering II extends the continuous-time ideas of the first course to discrete-time and state-space methods. This module covers sampling, the z-transform and the pulse transfer function, which are the mathematical foundation for digital control.

## Sampling and the z-transform

A signal is sampled at intervals T: x*(t) = Σ x(nT)·δ(t - nT). The z-transform is defined as X(z) = Σ_{n=0}^{∞} x(n) z^{-n}, with z = e^{sT}.

- It replaces the Laplace variable s and converts difference equations into algebra.
- Common pairs: unit impulse → 1; unit step → z/(z-1); a^n → z/(z-a); n → z/(z-1)².
- Properties: linearity, delay x(n-k) ↔ z^{-k}X(z), multiplication by n, final value theorem lim_{z→1}(z-1)X(z).

The s-plane left half maps inside the unit circle in the z-plane; the jω axis maps onto |z| = 1.

## Inverse z-transform

Methods: partial fractions, power series (long division), residues.

Example: X(z) = z/((z-1)(z-0.5)) → partial fractions → x(n) = 2 - (0.5)^{n-1}·... (check with residues). Practice with the standard pairs table: the goal is a sequence in closed form.

## Pulse transfer function

For a system G(s) preceded by a zero-order hold (ZOH), the pulse transfer function is:

G(z) = (1 - z^{-1}) · Z{ G(s)/s }

- The ZOH holds each sample constant over T, which is what a DAC does.
- Closed-loop: Y(z)/R(z) = G(z)/(1 + G(z)H(z)) for a unity-feedback digital loop.
- Difference equation y(k) = Σ a_i y(k-i) + Σ b_j u(k-j) can be implemented directly.

**Exam tip:** Always state T when writing G(z) - the same G(s) gives different pulse transfer functions for different sampling periods.

## Stability of sampled-data systems

A linear discrete system is stable when all roots of the characteristic equation lie inside the unit circle |z| < 1.

- Bilinear transformation z = (1+w)/(1-w) maps the unit circle onto the imaginary axis of w, so the Routh-Hurwitz criterion can be applied to the transformed polynomial.
- Jury's test is a direct algebraic criterion in z for second-order and higher polynomials.
- Marginal case: roots exactly on |z| = 1.

## Quick self-check

1. What is the z-transform of a unit step? - z/(z-1).
2. Where must poles lie for stability? - Inside the unit circle.
3. What does the ZOH do? - Holds each sample constant until the next one.
