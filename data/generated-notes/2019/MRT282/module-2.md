# FUNDAMENTALS OF ANALOG AND DIGITAL ELECTRONICS (MRT282) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 2 develops the op-amp as a signal-processing element. It covers the integrator and differentiator, comparators and the zero-crossing detector, sample-and-hold and isolation amplifiers, active filters, and finally the astable and monostable multivibrators that generate timing waveforms.

## Integrator and differentiator
Both use a capacitor with an op-amp but in opposite positions.
- Integrator: input resistor R and feedback capacitor C, V_o = -(1/RC)∫V_i dt. A step input gives a ramp and a square wave gives a triangle; it behaves as a low-pass filter.
- Differentiator: input capacitor C and feedback resistor R, V_o = -RC dV_i/dt. A square wave gives spikes; it behaves as a high-pass filter and is sensitive to noise.
- Practical circuits add a resistor at the input and a capacitor across the feedback to limit high-frequency noise.

## Comparator (inverting and non-inverting)
A comparator is an open-loop op-amp that compares the input with a reference and saturates at ±V_sat.
- Inverting comparator: reference on the + input, signal on the - input; the output goes low when V_in > V_ref.
- Non-inverting comparator: signal on the + input, reference on the - input; the output goes high when V_in > V_ref.
- Hysteresis (positive feedback) is added to avoid chatter near the threshold.

## Zero-crossing detector
- A comparator with the reference set to 0 V.
- The output changes state whenever the input crosses zero, so a sine input becomes a square wave.
- Used for waveform shaping, frequency measurement and phase detection.

## Sample and hold (S/H)
A sample-and-hold circuit samples an analog input and holds that value on a capacitor until the next sample.
- Built from an analog switch, a hold capacitor and buffer op-amps.
- Key parameters: acquisition time, droop rate and aperture error.
- Used at the front end of ADCs and in data-acquisition systems.

## Isolation amplifier
- Provides galvanic isolation between input and output using transformer, optical or capacitive coupling.
- Protects low-voltage circuits from high common-mode voltages and ground loops.
- Used in medical, industrial and power instrumentation.

## First-order active low-pass and high-pass filters
Active filters use an op-amp with an RC network; the op-amp gives gain and buffering.
- Low-pass filter: passes frequencies below the cutoff f_c = 1/(2πRC) and rolls off at -20 dB/decade above it.
- High-pass filter: passes frequencies above f_c = 1/(2πRC).
- At the cutoff the gain is 0.707 of the passband value (-3 dB).

**Exam tip:** Know the cutoff formula and the -20 dB/decade first-order slope.

## Band-pass and band-stop filters
- Band-pass: passes frequencies between f_L and f_H (a high-pass followed by a low-pass); centre frequency f_r = √(f_L f_H), bandwidth BW = f_H - f_L, and Q = f_r/BW.
- Band-stop (notch): rejects a band of frequencies; used to remove interference such as 50 Hz hum.

## Astable multivibrator
A free-running square-wave generator with no stable state.
- An op-amp version charges C through R until the feedback threshold ±βV_sat is reached, then the output switches.
- The frequency is set by the R and C values.
- Used as a clock source and for tone generation.

## Monostable multivibrator
A one-shot circuit with one stable state.
- A trigger produces a single output pulse of fixed width, after which the circuit returns to its stable state.
- The pulse width is set by the RC time constant.
- Used for pulse generation and switch debouncing.

## Quick self-check
1. **Q:** What is the output of an integrator for a square-wave input? **A:** A triangular wave.
2. **Q:** What is a zero-crossing detector? **A:** A comparator with a 0 V reference that changes output state whenever the input crosses zero.
3. **Q:** How does a monostable multivibrator differ from an astable one? **A:** A monostable has one stable state and gives one pulse per trigger; an astable has no stable state and runs freely.
