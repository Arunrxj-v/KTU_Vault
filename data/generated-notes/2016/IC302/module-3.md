# Control Engineering - II (IC302) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Frequency-response methods judge closed-loop behaviour from the open-loop response to sinusoidal inputs. This module covers Bode, polar and Nyquist plots, the stability margins, and the Routh-Hurwitz criterion as a time-domain cross-check.

## Bode plots

The Bode diagram has two logarithmic plots: magnitude 20 log|G(jω)| vs log ω, and phase ∠G(jω) vs log ω.

- Integrator (1/s): -20 dB/decade slope, -90° phase.
- Simple pole (1/(1+sT)): -20 dB/decade after the corner ω = 1/T, phase 0 to -90°.
- Simple zero: +20 dB/decade, phase 0 to +90°.
- Second-order factors: slope changes by ±40 dB/decade with resonance near ω_n if ζ is small.
- Construction: write the transfer function in time-constant form, plot asymptotes, add correction at corners.

## Polar plot and Nyquist criterion

The polar plot traces G(jω) in the complex plane as ω goes from 0 to ∞. The Nyquist plot adds the mirror image for ω from -∞ to 0.

Nyquist stability criterion: Z = N + P, where Z = closed-loop poles in the right half plane, P = open-loop right-half-plane poles, N = number of clockwise encirclements of -1 + j0.

- Stable closed loop with P = 0 requires no encirclement of -1.
- Useful for systems with delay or open-loop instability where Bode is awkward.

## Gain margin and phase margin

- Gain margin GM = -20 log|G(jω_pc)| dB, where the phase crosses -180° (ω_pc = phase crossover).
- Phase margin PM = 180° + ∠G(jω_gc), where |G| crosses 1 (ω_gc = gain crossover).
- Rules of thumb: PM 30-60° and GM > 6 dB give a reasonable, well-damped closed loop.
- Margins are read directly from the Bode plot.

**Exam tip:** State the definition of each margin with the formula before estimating it from the plot - definition marks are easier than estimation marks.

## Routh-Hurwitz criterion

Given the characteristic polynomial a_n s^n + ... + a_0, construct the Routh array. The system is stable if and only if all first-column entries are positive (no sign changes).

- Number of sign changes = number of right-half-plane roots.
- Special cases: a zero first element is replaced by ε; an all-zero row indicates roots symmetric about the origin (use the auxiliary polynomial from the row above and differentiate it).

## Quick self-check

1. Bode slope of a simple pole after its corner? - -20 dB/decade.
2. What does an encirclement of -1 in Nyquist mean? - Potential closed-loop instability.
3. Routh array with 2 sign changes means? - Two right-half-plane roots.
