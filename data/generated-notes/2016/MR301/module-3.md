# Linear Control Systems (MR301) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats stability and frequency-domain analysis. It covers pole location, the Routh-Hurwitz criterion, root-locus construction and the effect of poles and zeros, then frequency-response representation by polar plots, gain and phase margins and Bode plots.

## Concept of stability
A system is stable if its output remains bounded for a bounded input (BIBO stability) and returns to equilibrium after a disturbance. For a linear system, stability depends on pole location in the s-plane: all poles in the left half-plane means stable; any pole in the right half-plane means unstable; simple poles on the imaginary axis give marginal stability. The characteristic equation is 1 + G(s)H(s) = 0.

## Routh-Hurwitz criterion
A necessary condition is that all coefficients of the characteristic polynomial be positive with no missing terms. The Routh array is built from the coefficients, and the number of sign changes in the first column equals the number of closed-loop poles in the right half-plane. Special cases: a zero in the first column is replaced by a small ε; an all-zero row is handled with the auxiliary equation from the preceding row (indicating symmetrically placed roots).

## Root locus
The root locus plots closed-loop poles as gain K varies from 0 to ∞. Construction rules: branches start at open-loop poles (K = 0) and end at open-loop zeros or infinity; the number of branches equals the number of poles; a real-axis point belongs to the locus if the number of poles and zeros to its right is odd; asymptote angles are (2q+1)180°/(n−m) with centroid σ = (Σpoles − Σzeros)/(n−m); breakaway points satisfy dK/ds = 0; the imaginary-axis crossing follows from the Routh array; the departure angle from a complex pole is 180° + Σ angles of zeros − Σ angles of other poles. Adding a pole shifts the locus right (less stable); adding a zero pulls it left (more stable).

## Frequency response and polar plot
The frequency response is G(jω) evaluated for ω from 0 to ∞. A polar (Nyquist) plot traces magnitude against phase in the complex plane: at ω = 0 the magnitude equals the DC gain, and for a system with more poles than zeros the curve tends to the origin as ω → ∞.

## Gain margin, phase margin and Bode plot
Gain margin GM = −20 log|G(jωpc)|, where the phase-crossover frequency ωpc is where the phase equals −180°. Phase margin PM = 180° + ∠G(jωgc), where the gain-crossover frequency ωgc is where |G| = 0 dB. For a minimum-phase, open-loop stable system the closed-loop system is stable if GM > 0 dB and PM > 0°. The Bode plot draws 20 log|G| and phase against log ω; straight-line asymptotes simplify sketching (a pole gives −20 dB/decade and −90°, a zero +20 dB/decade and +90°). **Exam tip:** read the margins directly from the plot - GM at the −180° crossing, PM at the 0 dB crossing.

## Quick self-check
1. If the Routh first column has two sign changes, how many RHP poles are there? - Two.
2. What does the root locus show? - The closed-loop pole positions as K varies from 0 to ∞.
3. Define gain margin. - The amount by which the gain at the phase-crossover frequency can be increased before instability (in dB, the negative of the gain there).
