# Digital Signal Processing (EE407) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Real DSP hardware uses finite word lengths, so filter outputs differ from the ideal model. This module covers number representation, quantisation noise, coefficient and product errors, overflow and limit cycles, plus an introduction to the TMS320 family and MATLAB-based implementation.

## Fixed-point and floating-point representation
- **Fixed point:** Q-format, e.g., Q15 - one sign bit and 15 fraction bits, range [−1, 1). Uniform absolute precision, cheap hardware, but overflow risk.
- **Floating point:** sign, mantissa and exponent; wide dynamic range, better for low-level signals, but more complex hardware.

Comparison: fixed point is faster and cheaper but needs careful scaling; floating point is more accurate over a wide range at higher cost.

## Truncation and rounding errors
Quantising to b bits with step q = 2^{−b}: **truncation** discards low bits (error in [−q, 0]), **rounding** picks the nearest level (error in [−q/2, q/2]). Rounding is unbiased with lower error than truncation, which has a mean of −q/2.

## Quantisation noise power
Model the quantisation error e[n] as white, uniform on [−q/2, q/2], independent of the signal. Then mean = 0 and variance:
**σe² = ∫_{−q/2}^{q/2} e² (1/q) de = q²/12.**

For a b-bit quantiser over full-scale range R, q = R/2^b, giving the signal-to-quantisation-noise ratio for a full-scale sinusoid:
**SNR ≈ 6.02b + 1.76 dB.**

Passed through a filter with impulse response h[n], the output noise power is σe² Σ h²[n] - the filter's noise gain matters.

## Coefficient and product quantisation
- **Coefficient quantisation:** storing h[k] or a[k] in finite precision shifts poles and zeros. High-Q filters with closely spaced poles are most sensitive - a pole can move outside the unit circle and destabilise the filter.
- **Product quantisation:** every multiplication is rounded, injecting noise. Each multiplier is modelled as an additive noise source, scaled by its path to the output.

## Overflow, round-off noise and limit cycles
- **Overflow:** the result exceeds range - two's-complement wrap causes large oscillations; saturation (clipping) preserves sign and is preferred.
- **Round-off noise:** accumulates in recursive filters; the noise gain can be large when poles are near the unit circle.
- **Limit cycles:** zero-input oscillations caused by rounding in the feedback loop; reduced by magnitude truncation or error-feedback. **Scaling** (using Lp norms) prevents overflow while keeping the SNR acceptable.

## TMS320 family introduction
The TMS320 is Texas Instruments' DSP family. The **C24x** (part of C2000) is a 16-bit fixed-point controller with CPU, ALU, accumulator, multiplier, program/data memory and peripherals (timers, ADC, PWM) aimed at motor control. Instructions include load/store, MAC (multiply-accumulate), shifts and branches; a single-cycle MAC is what makes a DSP fast. A simple FIR program loops over samples, multiplying coefficients and accumulating. **MATLAB** provides filter design and simulation; hardware implementation writes the difference equation as a loop.

## Quick self-check
1. Quantisation noise variance for step q? - q²/12.
2. Why is coefficient quantisation dangerous in IIR filters? - It displaces poles and can cause instability.
3. Difference between truncation and rounding? - Truncation discards bits (biased); rounding chooses the nearest level (unbiased, half the error).
