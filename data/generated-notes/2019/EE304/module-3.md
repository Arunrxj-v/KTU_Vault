# Advanced Control Theory (EE304) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces nonlinear systems, their characteristics and types of nonlinearities, and the describing-function method of harmonic linearisation for relay, dead zone and saturation, including stability analysis of a single-loop autonomous system with one nonlinearity.

## Characteristics of nonlinear systems
- Superposition fails, the response depends on amplitude, limit cycles can exist, and jump resonance and multiple equilibria occur.
- Linear analysis is valid only locally or for small signals; nonlinear tools are needed.
- Common sources: saturation of amplifiers and valves, dead zone in gears, backlash, Coulomb friction, relay switching, hysteresis and nonlinear process dynamics.

## Types of nonlinearities
- **Inherent:** friction, backlash, saturation of magnetic materials, valve characteristics.
- **Intentionally introduced:** relays, on–off control, limiters, dead zone in controllers.
- **Mathematical forms:** polynomial (square, product, exponential), piecewise linear (dead zone, saturation, relay, hysteresis) and discontinuous (Coulomb friction).

## Describing function
- The describing function N(A) is the ratio of the fundamental output component to a sinusoidal input A·sin ωt: N(A) = (Y1/A)·e^(jφ1), where Y1 is the fundamental amplitude and φ1 its phase.
- Assumptions: the nonlinearity is odd and time-invariant, the input is sinusoidal, the linear part is a low-pass filter that attenuates higher harmonics, and no sub-harmonics are present.
- **Ideal relay (amplitude M):** N(A) = 4M/(πA).
- **Saturation (linear gain k up to limit A, then constant output kA):** for input amplitude X > A, N(X) = (2k/π)[sin⁻¹(A/X) + (A/X)√(1 − (A/X)²)]; for X ≤ A, N = k.
- **Dead zone (half-width δ, slope k):** for X > δ, N(X) = k − (2k/π)[sin⁻¹(δ/X) + (δ/X)√(1 − (δ/X)²)]; for X ≤ δ, N = 0.
- With both dead zone and saturation, the describing function combines the two effects.

**Exam tip:** Write the piecewise input–output relation and integrate over one period; most marks are for the fundamental Fourier coefficient.

## Stability analysis using describing functions
- The autonomous loop gives e = −N(A)·G(jω)·e, so a limit cycle requires 1 + N(A)·G(jω) = 0, i.e., G(jω) = −1/N(A).
- On the Nyquist plot, draw G(jω) and the locus −1/N(A); an intersection gives a possible limit cycle with amplitude A and frequency ω.
- The stability of the limit cycle is checked by perturbing A and seeing whether the operating point returns; a common rule uses the direction of the −1/N locus with increasing A relative to G.
- If the loci do not intersect, stability follows from the Nyquist criterion applied with the nominal N.
- Limitations: the method is approximate; it predicts limit cycles but not their exact waveform, and it fails for strong harmonics or several nonlinearities.

## Quick self-check
1. State the describing function of an ideal relay. — N(A) = 4M/(πA).
2. What condition predicts a limit cycle? — 1 + N(A)·G(jω) = 0.
3. Why must the linear part be low-pass for the method to work? — So the higher harmonics excited by the nonlinearity are attenuated.
