# ANALOG ELECTRONICS (PBEET304) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 4 covers active filters built with op-amps (Butterworth, Chebyshev and Bessel responses, and low-pass, high-pass, band-pass and notch configurations), op-amp waveform generators and the effect of slew rate. It ends with the internal structure of the 555 timer and its astable and monostable applications.

## Active filters - Butterworth, Chebyshev and Bessel
- Active filters use an op-amp with RC networks, avoiding bulky inductors and allowing gain.
- Butterworth: maximally flat passband response, monotonic - a good general-purpose choice.
- Chebyshev: ripple in the passband but a steeper transition for the same order.
- Bessel: maximally flat group delay (linear phase), best for pulse fidelity.

**Exam tip:** Match the response to the need: flatness (Butterworth), sharp cutoff (Chebyshev), pulse shape (Bessel).

## Low-pass and high-pass filters
- First-order low-pass: corner frequency fH = 1/(2πRC), slope −20 dB/decade above it.
- First-order high-pass: fL = 1/(2πRC), slope +20 dB/decade below it.
- Second-order sections (Sallen-Key or multiple feedback) give −40 dB/decade and can set Q.

## Band-pass and notch filters
- Band-pass = high-pass cascaded with low-pass (or a multiple-feedback design); f0 = 1/(2πRC) for the equal-component case.
- Quality factor Q = f0/BW sets the selectivity.
- Notch (band-stop) rejects a narrow band; the twin-T network is a classic choice for removing mains hum.

## Waveform generation - square, triangular and ramp
- Square wave: a Schmitt-trigger comparator with an RC feedback path forms an astable multivibrator; with trip levels ±VT the period is T ≈ 2RC·ln((1 + β)/(1 − β)), β = R1/(R1+R2).
- Triangular wave: integrate the square wave with an op-amp integrator; T = 4RC·VT/Vsat and f = R2/(4RC·R1).
- Ramp: an integrator with unequal charge and discharge paths, or a constant-current source charging a capacitor.
- Slew rate effect: since |dvo/dt| ≤ SR, high-frequency triangles lose amplitude and square edges become slopes; for full amplitude Vm the limit is f ≤ SR/(2πVm).

## Timer 555 IC - internal diagram
- Eight pins: 1 GND, 2 trigger, 3 output, 4 reset, 5 control, 6 threshold, 7 discharge, 8 VCC.
- Internal blocks: two comparators (threshold at 2/3 VCC, trigger at 1/3 VCC), a flip-flop, a discharge transistor and an output driver.
- A low trigger sets the flip-flop; a threshold voltage above 2/3 VCC resets it.

**Exam tip:** Trace the state through comparators → flip-flop → discharge transistor; that explains the charge and discharge of the external timing capacitor.

## Astable multivibrator using 555
- Free-running: C charges through RA + RB and discharges through RB between 1/3 and 2/3 VCC.
- T = 0.693(RA + 2RB)C, so f = 1.44/((RA + 2RB)C).
- Duty cycle = (RA + RB)/(RA + 2RB).

## Monostable multivibrator using 555
- One-shot mode: a trigger pulse produces a single output pulse of width T = 1.1·RA·C.
- Used for debouncing, pulse stretching and timers.

## Quick self-check
1. Which filter has linear phase? - Bessel.
2. Frequency of a 555 astable? - f = 1.44/((RA + 2RB)C).
3. How does slew rate limit waveform generation? - The op-amp output cannot change faster than SR, so shapes distort and the usable amplitude falls as frequency rises.
