# DIGITAL SIGNAL PROCESSING (ECT303) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the efficient computation of the DFT with the radix-2 FFT, the architecture of DSP processors (Harvard architecture, pipelining, MAC, TMS320C67xx), and finite word length effects - fixed vs floating point arithmetic and ADC quantization noise.

## Efficient Computation of DFT: Radix-2 FFT
The FFT exploits symmetry and periodicity of the twiddle factors: W_N^{k+N/2} = −W_N^k and W_N^{k+N} = W_N^k.
- Direct DFT: N² complex multiplications and N(N−1) adds - O(N²).
- Radix-2 FFT: (N/2) log₂N complex multiplications and N log₂N adds - O(N log N).
- Example: N = 1024 → DFT ≈ 1,048,576 multiplications; FFT ≈ 5,120 - about 200 times fewer.
- Requires N to be a power of 2; butterflies are combined in log₂N stages.
- **Exam tip:** compute the multiplication ratio for a given N to show the advantage.

## Radix-2 Decimation-in-Time (DIT) FFT Algorithm
- Split x[n] into even and odd indexed subsequences, compute their N/2-point DFTs, and combine:
  X[k] = E[k] + W_N^k O[k]; X[k + N/2] = E[k] − W_N^k O[k], k = 0..N/2 − 1.
- The basic butterfly: A = a + W_N^r b; B = a − W_N^r b - one complex multiplication (by W), two complex additions.
- Repeated decimation gives log₂N stages of N/2 butterflies.
- Input is bit-reversed for DIT when the output is in natural order (in-place computation).
- **Exam tip:** draw the butterfly and trace an 8-point DIT FFT flow graph.

## Computer Architecture for Signal Processing
DSP processors are optimized for real-time multiply-accumulate intensive loops.
- Harvard architecture: separate program and data memories with independent buses - allows fetching an instruction and two data operands in one cycle.
- Pipelining: overlapping instruction fetch, decode, execute stages so throughput is one instruction per cycle despite multi-cycle latency.
- MAC (multiply-accumulate) unit: performs Σ a_i·b_i in one cycle with an accumulator - the core operation of filtering and FFT.
- Additional features: barrel shifter, address generation units with circular addressing, hardware loop control.
- **Exam tip:** contrast von Neumann vs Harvard architecture in one line each.

## Introduction to the TMS320C67xx DSP
The TMS320C67xx is a floating-point VLIW DSP from Texas Instruments.
- Functional units: eight execution units (six ALU, two multipliers) organized in two data paths (A and B), allowing up to eight instructions per cycle (VLIW).
- Features: register files, instruction cache, EMIF for external memory, EDMA controller, on-chip program/data memory.
- It is optimized for high-throughput floating-point filtering, FFT and audio applications.
- In a block diagram, identify CPU core, memory, peripherals and buses.

## Finite Word Length Effects
In practice signals and coefficients are quantized, causing errors.
- Sources: ADC quantization, coefficient quantization, arithmetic round-off, overflow.
- Fixed-point arithmetic: uniform absolute precision, limited range, overflow wraps or saturates; Q-format represents fractions.
- Floating-point arithmetic: wide dynamic range, non-uniform precision, more costly hardware.
- ADC quantization noise: for an ideal B-bit ADC with step q = 2A/2^B, the error is often modelled as uniform white noise with variance σ_e² = q²/12, giving SQNR ≈ 6.02B + 1.76 dB for a full-scale sine.
- Overflow can cause violent oscillations in IIR filters; scaling and saturation logic mitigate it.
- **Exam tip:** derive the SQNR formula - it is asked repeatedly.

## Quick self-check
1. How many complex multiplications does an N-point radix-2 FFT need? - (N/2) log₂N.
2. What is a MAC operation? - Multiply two operands and add the product to an accumulator.
3. Why does floating point have better dynamic range than fixed point? - Its exponent scales the value, so precision is relative rather than absolute.
