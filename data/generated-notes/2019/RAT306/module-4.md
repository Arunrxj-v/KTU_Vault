# Signals and Systems (RAT306) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with fast computation of the DFT using radix-2 decimation-in-time and decimation-in-frequency FFT algorithms, IDFT computation with the FFT, and the structures of FIR and IIR filters.

## Radix-2 FFT
The FFT computes the N-point DFT with about N log2 N complex operations instead of N².
- The butterfly combines two values using the twiddle factor W_N^k = e^(−j2πk/N).
- Decimation-in-time (DIT): x[n] is split into even and odd sequences recursively; input in bit-reversed order, output in natural order.
- Decimation-in-frequency (DIF): X[k] is split into even and odd outputs; input in natural order, output in bit-reversed order.
- Example: N = 8 needs log2 8 = 3 stages of 4 butterflies each.
- Complexity: the direct DFT needs N² complex multiplications, the radix-2 FFT only (N/2) log2 N.
- Twiddle symmetry W_N^(k+N/2) = −W_N^k halves the coefficients to be stored.
- A DIF butterfly computes a' = a + b and b' = (a − b)W_N^k.
- Applications: spectral analysis, OFDM, and fast convolution using the DFT.
**Exam tip:** Draw the butterfly and the 8-point DIT flow graph.

## IDFT computation using radix-2 FFT
- x[n] = (1/N) conj(FFT(conj(X[k]))).
- The same FFT routine computes the inverse after conjugation and scaling, so no separate IDFT hardware is needed.

## FIR filter structures
- Direct form: a tapped delay line with multipliers, y[n] = Σ b_k x[n−k].
- Cascade form: a product of lower-order sections.
- Linear-phase FIR filters have symmetric coefficients, halving the multipliers.

## IIR filter structures
- Direct form I: separate delay chains for input and output.
- Direct form II (canonic): shared delay line with the minimum number of delay elements.
- Transposed form: obtained by reversing the signal flow graph and transposing operations.
- Cascade form: a product of second-order sections.
- Parallel form: a sum of second-order sections.
**Exam tip:** Compare direct form I and II on storage and sensitivity to coefficient quantization.

## Quick self-check
1. What is the advantage of the FFT over the direct DFT? - It reduces the number of complex multiplications from N² to about (N/2) log2 N.
2. Which FFT form gives bit-reversed output? - Decimation-in-frequency (DIF).
3. Why is direct form II called canonic? - It uses the minimum number of delay elements for a given filter order.
