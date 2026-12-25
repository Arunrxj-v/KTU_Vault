# Linear Control Systems (EE303) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats stability from three complementary angles: the location of poles in the s-plane and the Routh-Hurwitz algebraic test, the root locus graphical method, and frequency-response techniques using polar plots and Bode plots with gain and phase margins. These tools answer whether a closed-loop system is stable and how much parameter variation it can tolerate.

## Concept of stability
A linear time-invariant system is stable (BIBO) when every bounded input produces a bounded output.
- Necessary and sufficient: all poles of the closed-loop transfer function lie in the left half of the s-plane.
- Poles on the jω axis give marginal stability (sustained oscillation); right-half-plane poles give instability.
- For the characteristic equation 1 + G(s)H(s) = 0, stability depends only on the roots of this equation.

## Routh-Hurwitz criterion
Given the characteristic polynomial aₙsⁿ + ... + a₁s + a₀ = 0, arrange the coefficients in a Routh array.
- The number of sign changes in the first column equals the number of right-half-plane roots.
- A row of all zeros indicates roots symmetric about the origin; replace it with the derivative of the auxiliary polynomial from the row above.
- A zero first element is replaced by a small ε > 0 and the signs are examined in the limit.
- Necessary condition for all roots in the LHP: all coefficients present and of the same sign (sufficient only up to second order).

**Exam tip:** Routh is also used to find the range of a gain K for stability; state the limiting K where a row becomes zero, since that is the jω-axis crossing.

## Root locus method
The root locus is the set of closed-loop pole locations as a parameter (usually gain K) varies from 0 to ∞ for 1 + KG(s)H(s) = 0.

Construction rules:
- Number of branches equals the number of open-loop poles; branches start at poles (K = 0) and end at zeros or infinity.
- A point lies on the locus if the angle condition ∠G(s)H(s) = 180° (2k+1) holds and K = 1/|G(s)H(s)|.
- Locus on the real axis lies to the left of an odd number of real poles and zeros.
- Asymptote angles = (2k+1)180°/(n - m), centroid σ = (Σpoles - Σzeros)/(n - m).
- Breakaway/break-in points occur where dK/ds = 0.

Effect of poles and zeros: adding a pole pushes the locus right (less stable), adding a zero pulls it left (more stable).

## Frequency response and polar plot
Setting s = jω in the open-loop transfer function gives the frequency response.
- The polar (Nyquist) plot is the locus of G(jω)H(jω) as ω goes from 0 to ∞, drawn as magnitude and phase pairs.
- The Nyquist stability criterion relates closed-loop stability to encirclements of the point (-1, j0).
- Relative stability is judged by proximity of the plot to (-1, j0).

## Gain margin, phase margin and Bode plot
- Gain crossover frequency: |G(jω)H(jω)| = 1. Phase margin PM = 180° + phase at that frequency.
- Phase crossover frequency: phase = -180°. Gain margin GM = 1/|G| at that frequency (in dB, GM = -20 log|G|).
- For stability margins must be positive: GM > 0 dB and PM > 0°.
- A Bode plot shows 20 log|G| and phase against log ω; slopes of -20 dB/decade per pole help shape the sketch.
- Practical design ranges: PM of 30°-60° and GM of 6-12 dB give well-damped responses.

**Exam tip:** Converting the closed-loop magnitude 20 log(M_r) and resonant peak to ζ links frequency-domain specifications to time-domain overshoot.

## Quick self-check
1. What does a sign change in the first column of the Routh array indicate? - One right-half-plane root.
2. Where do root-locus branches end as K → ∞? - At open-loop zeros or along asymptotes to infinity.
3. Define phase margin. - 180° plus the phase of G(jω)H(jω) at the gain crossover frequency.
