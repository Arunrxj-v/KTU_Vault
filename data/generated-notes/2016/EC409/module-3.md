# Control Systems (EC409) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module asks whether a system's response stays bounded. It covers algebraic methods (Routh-Hurwitz), graphical methods (root locus, Nyquist, Bode) and frequency-domain specifications (gain margin, phase margin). It ends with controller choices (P, PI, PID) and the minimum-phase distinction.

## Routh-Hurwitz criterion
Definition: An algebraic test of absolute stability from the characteristic polynomial.
- Necessary condition: all coefficients positive for a stable system.
- Build the Routh array; the number of sign changes in the first column equals the number of right-half-plane poles.
- Special cases: a zero in the first column (use epsilon) and an all-zero row (auxiliary equation, indicating jw-axis roots).
- Example: for s^5 + s^4 + 15s^3 + 30s^2 + 44s + 24 = 0, build the array and count sign changes to comment on root locations.
**Past KTU question:** The characteristic equation ... investigate stability using the R-H criteria and comment on the location of roots; determine the range of K for stability.

## Root locus
Definition: The plot of closed-loop poles as a parameter (usually K) varies from 0 to infinity.
- Construction rules: branches start at open-loop poles (K = 0) and end at zeros or infinity; the real axis is part of the locus to the left of an odd number of poles and zeros; asymptote angles are (2q+1)180/(n-m); breakaway points solve dK/ds = 0; jw crossings come from the Routh array.
- Angle criterion: the sum of zero angles minus pole angles equals (2q+1)180; the magnitude criterion sets K.
**Past KTU question:** Explain the procedure for constructing root locus; sketch the root locus for G(s) = ... and comment on stability.

## Nyquist criterion
Definition: A frequency-response stability test that counts encirclements of -1.
- Z = N + P, where Z is the number of closed-loop RHP poles, N the clockwise encirclements of -1, and P the open-loop RHP poles.
- Plot G(jw)H(jw) for w from 0 to +infinity and mirror it for negative frequencies.
- Gain margin is 1/|G(jwpc)| at -180 degrees; phase margin is 180 + angle at gain crossover.
- It handles open-loop unstable plants and time delays, unlike Bode alone.
**Past KTU question:** State and explain the Nyquist stability criterion; comment on stability using the Nyquist criterion and plot for G(s) = (s+1)/(s-1).

## Bode plots and margins
Definition: Log-magnitude and phase plots versus frequency.
- Magnitude in dB: 20 log |G|; each pole contributes -20 dB/decade beyond its corner.
- Gain crossover (|G| = 1) determines phase margin; phase crossover (-180 degrees) determines gain margin.
- Sketching rules: corner frequencies at each pole/zero; the low-frequency slope is set by the system type.
- Example: for G(s) = 30/(s(s+1)(0.6s+1)), find wgc, then PM = 180 + angle(wgc), and GM from |G(jwpc)|.
- Minimum-phase systems have no RHP zeros; non-minimum-phase systems show extra phase lag.
**Past KTU question:** Sketch the Bode plot for the given transfer function and determine phase and gain margin; explain gain margin and phase margin; differentiate between minimum phase and non-minimum phase systems.

## Controllers
Definition: Devices or algorithms that shape the loop to meet specifications.
- P: proportional action; reduces error but leaves offset and speeds up the response.
- PI: removes steady-state error at the cost of more lag and slower response.
- PID: adds derivative action for damping and speed, but is sensitive to noise.
- Tuning: Ziegler-Nichols (open or closed loop) or model-based methods.
- Comparison: P is simple but has offset; PI has zero offset; PID gives the best transient performance when tuned.
**Past KTU question:** Compare P, PI and PID controllers.

## Quick self-check
1. How many RHP poles are there if the Routh first column changes sign three times?
   Answer: Three.
2. What is the phase margin when the loop phase is 180 degrees at gain crossover?
   Answer: Zero degrees (marginally stable).
3. When does the root locus lie on the real axis?
   Answer: On segments to the left of an odd number of open-loop poles and zeros.
