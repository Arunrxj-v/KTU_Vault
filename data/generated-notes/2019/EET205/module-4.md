# ANALOG ELECTRONICS (EET205) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies the op-amp to active filters and waveform generators, then studies the 555 timer. It compares filter approximations, gives first-order and band designs, shows how slew rate limits waveform generation, and ends with 555 astable and monostable circuits.

## Active Filters
Active filters use op-amps with RC networks, avoiding bulky inductors.
- Butterworth: maximally flat passband, moderate roll-off.
- Chebyshev: sharper roll-off but passband ripple.
- Bessel: maximally flat group delay, best phase response.
- Low-pass: first order has \(f_c=\frac{1}{2\pi RC}\) and gain \(-R_f/R_1\); second-order designs use Sallen-Key sections.
- High-pass: swap R and C; band-pass: cascade a low-pass and a high-pass; notch: twin-T network or state-variable filter.
For a first-order low-pass, \(A_v=\frac{-R_f/R_1}{1+jf/f_c}\); the high-pass is \(A_v=\frac{-j(f/f_c)(R_f/R_1)}{1+jf/f_c}\). A second-order band-pass has centre frequency \(f_0=\sqrt{f_Lf_H}\), bandwidth \(f_H-f_L\) and quality factor \(Q=f_0/(f_H-f_L)\).
An n-pole filter rolls off at \(20n\) dB/decade.
**Exam tip:** The cutoff frequency is where the gain falls 3 dB below its passband value.

## Waveform Generation Using Op-Amps
- Square wave: an astable comparator with capacitor feedback, or a Schmitt trigger plus integrator loop.
- Triangular wave: integrate a square wave with an op-amp integrator.
- Ramp: integrate a constant, or charge a capacitor with a constant-current source.
- The oscillator frequency is set by the RC time constant and the comparator thresholds.
- Slew rate limits the highest distortion-free frequency: \(f_{max}=\frac{SR}{2\pi V_p}\).

## 555 Timer IC
Internally the 555 has two comparators (threshold at \(\frac{2}{3}V_{CC}\), trigger at \(\frac{1}{3}V_{CC}\)), an RS flip-flop, a discharge transistor and an output buffer. The timing capacitor charges toward \(V_{CC}\) until it reaches the threshold level, then discharges until it reaches the trigger level; the flip-flop toggles at each crossing and drives both the discharge transistor and the output buffer.
- Astable multivibrator: \(T_{high}=0.693(R_1+R_2)C\), \(T_{low}=0.693R_2C\), \(f=\frac{1.44}{(R_1+2R_2)C}\), duty cycle \(\frac{R_1+R_2}{R_1+2R_2}\).
- Monostable multivibrator: output pulse \(T=1.1RC\).
**Exam tip:** In astable mode the capacitor charges through \(R_1+R_2\) but discharges through \(R_2\) only - that is why the charge and discharge times differ, and why the duty cycle is always above 50% unless a diode is added across \(R_2\).

## Quick self-check
1. Which filter approximation gives the flattest passband?
   *Butterworth.*
2. What is the frequency of a 555 astable oscillator?
   *\(f=1.44/((R_1+2R_2)C)\).*
3. What limits the maximum frequency of an op-amp triangle generator?
   *The op-amp slew rate.*
