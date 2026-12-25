# LINEAR CONTROL SYSTEMS (EET302) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module analyses stability and performance in the frequency domain. It covers Bode, polar and Nyquist plots, gain and phase margins, and the Nichols chart, and relates frequency-domain specifications to time-domain behaviour. These graphical methods remain standard tools for controller design.

## Bode Plot Construction
- Magnitude 20 log|G(jω)| in dB and phase ∠G(jω) are plotted against log ω.
- Each pole or zero contributes a corner at its break frequency, changing the slope by ∓20 dB/decade (±90° phase).
- A constant gain K shifts the magnitude curve by 20 log K without affecting phase.
- Factor the transfer function into gain, first-order and quadratic factors before sketching.

**Exam tip:** Start from the low-frequency asymptote and change slopes at each corner frequency.

## Gain Margin and Phase Margin: Stability Analysis
- Gain margin GM = −20 log|G(jωpc)| at the phase-crossover frequency where phase = −180°.
- Phase margin PM = 180° + ∠G(jωgc) at the gain-crossover frequency where |G(jω)| = 0 dB.
- For minimum-phase systems, stability requires GM > 0 dB and PM > 0°.
- Typical design targets are PM of 30–60° and GM of 6–12 dB.

**Exam tip:** Read the crossover frequencies accurately; they determine the margins.

## Frequency-Domain Specifications
- Resonant peak Mr and resonant frequency ωr describe closed-loop transient behaviour.
- Bandwidth ωb is where the closed-loop magnitude falls to 70.7% (−3 dB).
- For a second-order system, Mr ≈ 1/(2ζ√(1 − ζ²)) for 0 < ζ < 0.707.
- A larger Mr means more overshoot; a larger bandwidth means a faster response.

## Correlation Between Time-Domain and Frequency-Domain Responses
- Mr and Mp both increase as ζ decreases; Mr predicts overshoot.
- Resonant frequency ωr = ωn√(1 − 2ζ²); bandwidth ωb = ωn√((1 − 2ζ²) + √(4ζ⁴ − 4ζ² + 2)).
- Bandwidth is roughly proportional to natural frequency, i.e. to speed of response.
- An empirical relation links phase margin to damping: ζ ≈ PM/100.

**Exam tip:** Higher Mr corresponds to larger overshoot; state this when comparing plots.

## Polar Plot
- The polar plot traces G(jω) in the complex plane as ω goes from 0 to ∞.
- Magnitude and phase are read directly from the locus.
- Gain margin is the reciprocal of the distance from the origin to the −1 point along the negative real axis; phase margin is the angle from the −1 point to the locus at |G| = 1.
- It gives a clear geometric picture of relative stability.

## Nyquist Stability Criterion
- N = Z − P: N is the net number of clockwise encirclements of −1, Z the closed-loop RHP poles and P the open-loop RHP poles.
- For closed-loop stability N = −P, i.e. the −1 point is encircled counterclockwise exactly P times.
- The Nyquist plot maps the entire right half-plane via the Nyquist contour, so it handles open-loop unstable systems.
- Systems with delays or non-minimum-phase zeros are assessed reliably only with Nyquist.

**Exam tip:** Always state P, N and Z explicitly when applying the criterion.

## Concept of the Nichols Chart
- The Nichols chart plots open-loop phase (degrees) against gain (dB).
- Contours of constant closed-loop magnitude and phase are overlaid on the chart.
- It combines Bode and Nyquist information and makes margins and Mr easy to read.
- It is convenient for compensator design because adding a controller simply shifts the curve.

## Quick self-check
1. Define phase margin. → 180° plus the phase at the gain-crossover frequency.
2. State the Nyquist criterion relation. → N = Z − P.
3. What does a larger resonant peak imply? → Smaller damping and larger overshoot.
