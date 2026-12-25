# Digital Signal Processing (MR362) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module examines the effects of finite word length in digital filters: number representations, quantization errors, overflow and limit cycles. It closes with an introduction to the TMS320 family and its C24x architecture and instruction set.

## Fixed-point and floating-point representations
Digital filters store numbers with finite precision.
- Fixed point: a sign bit, integer bits and fraction bits; uniform absolute precision, limited range.
- Floating point: sign, exponent and mantissa; wide dynamic range at the cost of complexity and non-uniform precision.
- Two's complement is standard for fixed-point DSP because addition is simple and overflow wraps predictably.
- Comparison: fixed point is faster and cheaper; floating point is easier to design with and less prone to overflow.
**Exam tip:** For a `Q15` format, the range is `-1` to nearly `+1` with resolution `2^{-15}`.

## Truncation and rounding errors
Quantizing a number to fewer bits introduces error.
- Truncation discards low-order bits; the error lies between `-q` and `0` for two's complement, with mean `-q/2`.
- Rounding chooses the nearest representable value; the error lies between `-q/2` and `q/2`, with zero mean.
- Rounding has half the error variance of truncation and no bias, at slightly more hardware cost.
- Error variance for rounding: `σe² = q²/12`, where `q = 2^{-b}` is the quantization step.

## Quantization noise power
Modeling the quantizer as an additive white noise source gives a useful analysis.
- Error is assumed uniform over one step, zero mean, uncorrelated with the signal: variance `σe² = q²/12`.
- Signal-to-quantization-noise ratio for a full-scale sinusoid: `SQNR ≈ 6.02b + 1.76 dB`.
- Each additional bit improves SQNR by about `6 dB`.
- The noise power at the filter output is the input noise power shaped by the filter's noise transfer function.

## Coefficient quantization
Filter coefficients must also be represented with finite precision.
- Errors shift pole and zero locations, changing the frequency response.
- High-order direct-form structures are very sensitive; cascade second-order sections are much better.
- Poles may move outside the unit circle, causing instability.
- Pole sensitivity is worst when poles are clustered near the unit circle.

## Product quantization error
Each multiplication result is quantized before accumulation.
- Each multiplier contributes an independent noise source of variance `q²/12`, scaled by the square of its coefficient path to the output.
- Output noise is the sum of these contributions weighted by the impulse responses from each injection point.
- More multipliers and larger filter gains increase output noise.
- Use double-width accumulators to reduce error.

## Overflow error and round-off noise
Addition can exceed the representable range.
- Two's-complement overflow wraps around, producing large sign-reversal errors; saturation limits the value but introduces distortion.
- Round-off noise is the accumulated quantization noise; scaling keeps signals below full scale to avoid overflow.
- There is a trade-off: more headroom reduces overflow but lowers SNR.
- Scaling by `L2` or `L∞` norms sets the dynamic range at internal nodes.

## Limit cycle oscillations and scaling
Feedback filters can sustain small oscillations with zero input due to quantization.
- Granular limit cycles arise from product rounding in the feedback loop.
- Overflow limit cycles can occur with large-signal wrap-around; saturation arithmetic avoids them.
- Dead-band behaviour: the filter output may stick at a small nonzero value.
- Scaling (signal normalization) and improved structures (cascade, lattice) mitigate these effects.

## TMS320 family and C24x architecture
The TMS320 is a family of fixed-point DSPs for real-time processing.
- C24x: 16-bit fixed-point core with a program bus and data buses, hardware multiplier, accumulator, and on-chip memory and peripherals.
- Harvard architecture allows simultaneous instruction and data fetch; pipelining speeds execution.
- Instruction set includes arithmetic, logic, shift, load/store, branch and MAC instructions; single-cycle multiply–accumulate is key for filters.
- A simple FIR program loops over MAC instructions with circular addressing.
**Exam tip:** Be able to outline the MAC-based FIR inner loop; it is the classic DSP programming example.

## Quick self-check
1. What is the variance of uniform rounding error? Answer: `q²/12`.
2. How does SQNR change per extra bit? Answer: It improves by about `6 dB`.
3. Why are cascade structures preferred with short coefficient word lengths? Answer: They are far less sensitive to coefficient quantization than high-order direct forms.
