# NETWORK THEORY (EC201) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Network functions describe the s-domain response of one-port and two-port networks as a ratio H(s) = N(s)/D(s). Their poles and zeros reveal the natural time response, the frequency response and the stability of the network.

## Driving point and transfer functions
- Driving point impedance Z(s) = V(s)/I(s) at the same port; driving point admittance Y(s) = 1/Z(s).
- Transfer functions: voltage ratio V₂/V₁, current ratio I₂/I₁, transfer impedance V₂/I₁, transfer admittance I₂/V₁.
- H(s) = N(s)/D(s) has real coefficients; poles are roots of D(s), zeros are roots of N(s).
- Example: a series RLC input impedance Z(s) = R + sL + 1/(sC) = (s²LC + sRC + 1)/(sC): a pole at s = 0 and zeros where the numerator vanishes.

## Computation for ladder and non-ladder networks
- Ladder networks: continue-fraction evaluation from the far end, Z_in = Z₁ + Z₂ ∥ (Z₃ + ...). For a terminated ladder, work backwards from the load Z_L.
- Non-ladder networks: mesh/node analysis in s with sources and initial conditions zero, or apply a test source: Z_in = V_test(s)/I_test(s) and H(s) = output/source.
- Normalize into pole-zero form H(s) = k (s−z₁)(s−z₂).../((s−p₁)(s−p₂)...).

## Poles, zeros and their significance
- Poles are the natural frequencies: each pole contributes a term e^(p t). A pole at −α decays; poles on the jω axis give sustained oscillation.
- Zeros are frequencies where the response is zero (no transmission); they shape amplitude and phase.
- The pole-zero plot shows the time response (left half-plane = decaying), the amplitude response (distance from zeros over distance from poles) and the phase.

## Properties and necessary conditions
For driving point immittance functions:
- Poles and zeros are real or in conjugate pairs; imaginary-axis poles and zeros are simple.
- All poles and zeros lie in the left half-plane or on the imaginary axis (positive-real function).
- Residues at poles are positive and the reactance slope is positive.

For transfer functions: stable networks have no poles in the right half-plane; zeros may lie anywhere.

## Time response, amplitude/phase response and stability
- Time response: inverse Laplace of H(s) after partial fractions; the dominant pole nearest the jω axis sets the settling behaviour.
- Amplitude |H(jω)| = product of distances from zeros / product of distances from poles; phase φ(ω) = Σ∠(jω − z_i) − Σ∠(jω − p_i).
- BIBO stability: all poles strictly in the left half-plane. Simple jω-axis poles give a marginally stable (bounded) response; right half-plane or repeated jω poles are unstable.
- Routh–Hurwitz criterion checks stability from denominator coefficients without finding roots.
**Exam tip:** "necessary conditions" questions expect: real coefficients, poles/zeros of driving point functions in the LHP or on the jω axis, and the positive-real property.

## Quick self-check
1. What does a pole at s = −5 imply in the time domain? - A decaying exponential term e^(−5t).
2. What is the condition for BIBO stability? - All poles lie strictly in the left half-plane.
3. How is the phase response obtained from the pole-zero plot? - Sum of the angles from zeros minus sum of the angles from poles, evaluated at s = jω.
