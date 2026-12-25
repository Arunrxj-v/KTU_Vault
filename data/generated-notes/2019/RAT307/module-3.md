# Control Systems (RAT307) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with stability - the most basic requirement of any control system. It defines the different notions of stability, presents the Routh-Hurwitz algebraic test, and then develops the root locus method, which shows graphically how closed-loop poles move as the gain varies and how additional poles and zeros reshape the response.

## Asymptotic and BIBO stability
A system is **asymptotically stable** if its natural response decays to zero for any non-zero initial condition; that happens exactly when all poles of the transfer function lie in the open left half-plane. A system is **BIBO stable** (bounded-input bounded-output) if every bounded input produces a bounded output - the same pole condition for proper rational transfer functions.

Key points: poles on the imaginary axis give marginal stability (sustained oscillation or a constant output); repeated poles on the jω axis or poles in the right half-plane give instability; a stable system's impulse response must be absolutely integrable. For a polynomial s^n + a₁s^(n−1) + ... + a_n, a *necessary* condition is that all coefficients be positive - useful as a quick check.

**Exam tip:** necessary ≠ sufficient - always follow the coefficient check with Routh's array before declaring stability.

## Routh-Hurwitz criterion
The criterion determines how many closed-loop poles lie in the right half-plane without solving for them. Build the Routh array from the characteristic polynomial a₀sⁿ + a₁sⁿ⁻¹ + ... :

- Row 1: a₀, a₂, a₄ ...; Row 2: a₁, a₃, a₅ ...
- Each subsequent entry: b₁ = (a₁a₂ − a₀a₃)/a₁, b₂ = (a₁a₄ − a₀a₅)/a₁, and so on.

The number of sign changes in the first column equals the number of right-half-plane roots; for stability there must be no sign change and every first-column entry must be positive.

Special cases: (i) a zero in the first column - replace it by a small positive ε; (ii) an entire row of zeros - form the auxiliary polynomial from the row above, differentiate it, and use the derivative's coefficients.

**Exam tip:** the special cases are the favourite exam trap - state how you handled them explicitly.

## Root locus - basic ideas
The root locus is the path traced by the closed-loop poles as a parameter (usually gain K) varies from 0 to ∞ for 1 + K·G(s)H(s) = 0.

Key points: each locus segment starts at an open-loop pole (K = 0) and ends at an open-loop zero or infinity (K → ∞); the locus exists only where the angle condition is satisfied, and points on it satisfy |G(s)H(s)| = 1/K.

## Construction of the root locus
Rules for sketching:

1. Number of branches = number of open-loop poles; the locus is symmetric about the real axis.
2. On the real axis, a segment lies to the left of an odd number of poles + zeros.
3. Asymptotes: number n − m (poles − zeros), angles (2q + 1)180°/(n − m), centroid σ_a = (Σ poles − Σ zeros)/(n − m).
4. Breakaway/break-in points: roots of dK/ds = 0 where K = −1/G H.
5. jω crossings from the Routh array or by substituting s = jω.
6. Departure/arrival angles from poles/zeros using the angle condition.

Tiny example: for G(s) = K/[s(s + 2)], branches leave 0 and −2, meet at s = −1 (breakaway), then travel vertically - so the closed-loop system becomes oscillatory for K > 1.

## Effect of adding poles and zeros
Adding an open-loop zero pulls the locus towards the left and generally improves stability and speeds the response. Adding an open-loop pole pushes branches towards the right half-plane, reduces relative stability and tends to slow the response. On the real-axis segment, an extra pole or zero flips the odd/even condition to its right, which is why a compensator's placement matters.

Key points: a pole added near the origin is the worst case (it acts like an integrator); a zero near the origin acts like a differentiator and attracts branches.

**Exam tip:** for "sketch the root locus" questions, mark poles and zeros first, then asymptotes, breakaway points and jω crossings - examiners allocate marks for each of these elements.

## Quick self-check
1. Where must the poles lie for asymptotic stability? - Strictly in the open left half-plane.
2. How many right-half-plane roots if the first column of the Routh array has two sign changes? - Exactly two.
3. What does adding an open-loop zero generally do to the root locus? - It bends the locus to the left, improving stability and speed of response.
