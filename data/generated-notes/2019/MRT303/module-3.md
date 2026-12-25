# LINEAR CONTROL SYSTEMS (MRT303) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Stability is the most important property of a feedback system. This module examines pole location in the s-plane, the Routh-Hurwitz criterion, the root locus method, and frequency-response tools: polar plots, gain and phase margins, and Bode plot stability analysis.

## Concept of stability and pole location
A linear time-invariant system is stable if every bounded input produces a bounded output. For a transfer function this requires all poles to have negative real parts (left half-plane).

- Right-half-plane pole → unbounded (unstable) response.
- Simple pole on the jω-axis → marginally stable (sustained oscillation).
- Repeated pole on the jω-axis → unstable.

## Routh-Hurwitz stability criterion
Form the Routh array from the characteristic polynomial coefficients. The number of sign changes in the first column equals the number of right-half-plane roots.

- **Special case 1 (zero in first column):** replace it by ε (or multiply the polynomial by \(s+a\)) and continue.
- **Special case 2 (entire row zero):** form the auxiliary equation from the row above, differentiate it, and use the result in the zero row.

**Exam tip:** The criterion is also used to find the range of gain \(K\) for stability; the critical K occurs where a row of zeros appears (marginal stability).

## Root locus method
The root locus traces closed-loop poles as K varies from 0 to ∞ in \(1+KG(s)H(s)=0\).

Construction rules:
- Number of branches equals the number of open-loop poles; each branch starts at a pole (K=0) and ends at a zero or infinity (K=∞).
- The locus is symmetric about the real axis.
- Real-axis segments lie to the left of an odd number of poles + zeros.
- Asymptote angles \((2q+1)180°/n\) and centroid \(\sigma_a=(\sum p-\sum z)/(n-m)\).
- Breakaway points satisfy \(dK/ds=0\); departure/arrival angles follow from the angle criterion.

**Effect of poles and zeros:** adding a pole pulls the locus to the right (reduces stability), adding a zero pulls it to the left. The location of the dominant complex poles determines \(\zeta\), \(\omega_n\) and hence overshoot and settling time.

## Frequency response and polar plot
The frequency response \(G(j\omega)\) is plotted as ω varies from 0 to ∞ in the polar plane, showing the magnitude and phase at each frequency. It conveys the steady-state sinusoidal behaviour of the system and is the basis of the Nyquist criterion.

## Relative stability: gain margin and phase margin
- **Gain margin:** \(GM=1/|G(j\omega_{pc})|\), in dB \(GM_{dB}=-20\log|G(j\omega_{pc})|\), where the phase crossover \(\omega_{pc}\) satisfies \(\angle G=-180°\).
- **Phase margin:** \(PM=180°+\angle G(j\omega_{gc})\), where the gain crossover \(\omega_{gc}\) satisfies \(|G|=1\) (0 dB).

Positive GM and PM indicate a stable closed-loop system; larger margins give better damping and robustness.

## Bode plot stability analysis
Bode plots show \(20\log|G(j\omega)|\) and phase versus \(\log\omega\).

- Read GM at the phase crossover and PM at the gain crossover.
- The slope near the 0 dB crossing indicates stability: −20 dB/dec is generally stable, −40 dB/dec marginal, steeper slopes tend to be unstable.
- For minimum-phase systems, closed-loop stability requires \(PM>0\) and \(GM>0\).

**Exam tip:** Sketch the asymptotic magnitude plot from corner frequencies of each factor, then compute margins from exact expressions at the crossovers.

## Quick self-check
1. When is a system marginally stable? → when it has simple poles on the jω-axis.
2. What does each Routh-array sign change indicate? → one right-half-plane root.
3. Define phase margin. → \(180°+\) phase at the gain crossover frequency.
