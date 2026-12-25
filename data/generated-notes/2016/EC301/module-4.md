# Digital Signal Processing (EC301) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers efficient DFT computation with the radix-2 decimation-in-time FFT, the hardware architecture of DSPs (Harvard architecture, pipelining, MAC, TMS320C67xx), and finite word-length effects in fixed- and floating-point implementations.

## Fast Fourier Transform - computational advantage
- The DFT needs `N²` complex multiplications and `N(N−1)` additions; the FFT needs about `(N/2) log2 N` butterflies, i.e. `N log2 N` operations - a huge saving for large N.
- Example: `N = 1024` → direct `≈ 10^6` multiplications, FFT `≈ 5120` butterflies.

## Radix-2 decimation-in-time (DIT) FFT
- Split `x[n]` into even and odd sequences:
  `X[k] = E[k] + W_N^k O[k]`, `X[k + N/2] = E[k] − W_N^k O[k]`, for `k = 0..N/2 − 1`.
- **Butterfly:** two inputs `a, b` give `a + W b` and `a − W b` - one complex multiply and two adds.
- `log2 N` stages, each `N/2` butterflies. Bit-reversal of the input (for DIT) and in-order output - a standard viva question.
- **Exam tip:** draw the 8-point signal flow graph - it appears repeatedly in exams.

## Computer architecture for signal processing
- **Harvard architecture:** separate program and data memories with separate buses → simultaneous instruction fetch and data access.
- **Pipelining:** overlapping instruction fetch, decode, execute stages; increases throughput.
- **MAC unit:** multiply-accumulate in one cycle - the heart of convolution and filtering: `acc = acc + a[i]*b[i]`.
- **TMS320C67xx:** a VLIW floating-point DSP; functional units (multiple ALUs/multipliers), register files, on-chip memory, DMA and peripherals. Know its functional block diagram at the level of "CPU + memory + peripherals".
- **Exam tip:** explain why a DSP needs a MAC and a Harvard architecture - one line each earns full marks.

## Finite word-length effects
DSP hardware represents numbers with limited bits, giving errors:
- **Quantization of input** (ADC): modeled as additive white noise with variance `q²/12`, `q = 2^{−b}` for a b-bit ADC.
- **Coefficient quantization:** shifts the poles/zeros - feedback structures (direct form) are more sensitive; cascade/parallel forms are preferred.
- **Round-off noise in arithmetic:** accumulates through multiplications and additions.
- **Overflow and limit cycles:** saturation can cause oscillations; scaling avoids overflow.
- **Fixed-point vs floating-point:** fixed-point is fast, cheap and needs scaling; floating-point has wide dynamic range but is more complex and slower.
- **SQNR** for a full-scale sine with b-bit ADC: `6.02 b + 1.76 dB` - a formula worth memorizing.

## Quick self-check
1. How many butterflies are in an N-point radix-2 FFT? - `(N/2) log2 N`.
2. Why is bit reversal needed in DIT? - Because the input is decimated in time while the output stays in natural order.
3. What is the quantization noise power of an ideal b-bit ADC? - `q²/12` with `q = 2^{−b}` (full-scale 1).
