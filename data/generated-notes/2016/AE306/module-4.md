# Digital Signal Processing (AE306) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module studies finite word-length effects that separate ideal DSP theory from hardware: number representations, quantisation and overflow errors, limit cycles and scaling. It ends with an introduction to the TMS320 family and the C24x processor, its assembly language, and MATLAB/TMS320 implementation.

## Fixed-point and floating-point number representations
Fixed-point uses a Q-format: a word of B bits with a fixed binary point, giving resolution 2^{−f} for f fractional bits; two's complement represents negatives. Floating-point (IEEE 754: sign, exponent, mantissa) covers a huge dynamic range with roughly constant relative precision. Fixed-point is cheaper and faster; floating-point is easier to design with and has far better dynamic range.

## Truncation and rounding errors
Quantisation replaces a real number by its nearest representable value. Truncation discards low bits (for two's complement, error in [−Δ, 0], where Δ = 2^{−b}); rounding to nearest gives error in [−Δ/2, Δ/2]. Rounding has zero mean and lower variance; truncation has a mean bias of −Δ/2. The error variance for rounding is Δ²/12.

## Quantization noise and derivation of quantization noise power
Model the quantisation error e[n] as white noise, uniform in [−Δ/2, Δ/2] and independent of the signal. Its power is E[e²] = (1/Δ)∫_{−Δ/2}^{Δ/2} e² de = Δ²/12. For a full-scale sinusoid of amplitude A = 2^{b−1}Δ, signal power is Δ²2^{2b}/8, giving SNR = 6.02b + 1.76 dB. **Exam tip:** this derivation and the SNR formula are classic exam questions.

## Coefficient quantization error
Storing filter coefficients in finite precision moves poles and zeros, changing the frequency response and possibly destabilising an IIR filter. Sensitivity grows with high Q and clustered poles; cascade second-order sections, careful pairing/ordering, and longer word length are the standard remedies.

## Product quantization error
Every multiplication is rounded, injecting noise at each product node. The output noise variance is found by treating each error source as white noise and summing σ_e²·Σ h[n]² over the equivalent transfer function from that node to the output.

## Overflow error and round-off noise power
Addition can overflow the word range; two's-complement wrap-around causes large sign changes, while saturation clips more gracefully. Scaling keeps signals within range. The round-off noise power at the output is σ_e² Σ_n h[n]², possibly summed over several sources.

## Limit cycle oscillations
With feedback and rounding, IIR filters can sustain small zero-input oscillations (granular limit cycles) or larger overflow oscillations even with no input. Dead-band behaviour arises from quantisation. Remedies: longer word length, saturation arithmetic, error-feedback (noise shaping), and cascade structures.

## Signal scaling
To prevent overflow, signals are scaled at internal nodes, e.g. by the L∞ norm (max |h[n]|) or the L2 norm of the transfer function. Scaling trades overflow risk against noise amplification and dynamic range; headroom is left deliberately.

## Introduction to the TMS320 family and C24x architecture
The TMS320 family spans fixed- and floating-point DSPs for control, audio, communications and motor drives. The TMS320C24x is a 16-bit fixed-point DSP for real-time control: a CPU with ALU, multiplier, shifter and registers, Harvard architecture with separate program and data buses, on-chip memory, and peripherals such as event managers (PWM), ADC, SCI/SPI/CAN and timers. Pipelining allows many instructions per cycle.

## Assembly language instructions and simple programs
The C24x instruction set includes arithmetic (ADD, SUB, MPY, MAC), logical, load/store, branch and control instructions with immediate, direct, indirect and register addressing modes. A simple program loads two operands, multiplies or adds them, and stores the result; assembly directives define sections and data.

## Design and implementation: MATLAB and TMS320
MATLAB supports design and analysis with butter, cheby1, fir1, freqz and filter, and can generate C code. TMS320 implementation uses Code Composer Studio to write, compile, debug and download code to the board. The syllabus treats this as a demo/assignment component.

## Quick self-check
1. What is the quantisation noise power for a uniform rounding error of step Δ? Δ²/12.
2. What is the SNR of a full-scale sinusoid quantised with b bits? Approximately 6.02b + 1.76 dB.
3. What causes limit cycles in IIR filters? Feedback combined with product rounding or overflow nonlinearities.

