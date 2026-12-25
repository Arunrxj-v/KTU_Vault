# Micro Mechatronic Systems (HNMTT409) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Signal conditioning and embedded computation turn micro-sensor signals into useful action. This module covers the analog front end, data conversion and digital control.

## Signal Conditioning
Raw sensor signals are small and noisy.
- Instrumentation amplifiers provide high input impedance, differential input and common-mode rejection.
- Wheatstone bridge outputs are millivolt-level, so gain and filtering follow.
- Anti-aliasing low-pass filters are required before sampling.
- Noise analysis: thermal, shot and flicker noise set the floor; averaging reduces white noise by the square root of the number of samples.
- Chopping and auto-zeroing reduce offset and low-frequency drift in precision front ends.

## ADC and DAC
Conversion links the analog and digital worlds.
- ADC metrics: resolution in bits, sampling rate, effective number of bits, and SNR = 6.02 N + 1.76 dB for an ideal N-bit converter.
- SAR converters suit moderate speed and power; sigma-delta converters suit high resolution and low bandwidth.
- Quantisation error sets the noise floor; oversampling and dithering improve effective resolution.
- DACs reconstruct control signals, typically with a zero-order hold.
- Anti-alias filtering and reference stability often limit effective resolution more than quantisation does.

## Microcontrollers and Real-Time Control
Embedded processors execute the control law.
- Requirements: deterministic timing, interrupts, timers, PWM peripherals and low power.
- The sampling period trades computation against control bandwidth.
- Fixed-point versus floating-point arithmetic affects cost and precision.
- Watchdogs and fault handling ensure safety.
- Interrupt latency and jitter bound the achievable control loop rate.

## Digital Control and PID
Control closes the loop.
- PID output is K_p e + K_i integral of e + K_d de/dt; the discrete form uses differences and sums.
- Derivative kick and integrator windup are mitigated by filtering and clamping.
- Stability is analysed from the poles of the closed-loop characteristic equation in the z domain.
- Ziegler-Nichols tuning is a starting point; model-based design improves it.

## Quick self-check
1. **What does an instrumentation amplifier provide?** High input impedance and common-mode rejection for differential signals.
2. **What does a 12-bit ADC give for ideal SNR?** About 74 dB.
3. **What is integrator windup?** Accumulation of error while the actuator saturates, causing overshoot.
