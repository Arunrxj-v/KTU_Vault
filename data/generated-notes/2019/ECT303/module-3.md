# DIGITAL SIGNAL PROCESSING (ECT303) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module first shows how to realize a discrete-time system as a block diagram or signal flow graph (FIR and IIR structures), then introduces multirate processing - decimation and interpolation with their anti-aliasing and anti-imaging filters.

## Structures for Realization of Discrete-Time Systems
A transfer function H(z) can be implemented in many equivalent structures differing in arithmetic, storage and sensitivity to coefficient quantization.
- Block diagram: uses delay (z⁻¹), adder and multiplier blocks.
- Signal flow graph: nodes are variables, directed branches are gains; the same system is represented compactly.
- Equivalence is by the same H(z), but finite-word-length behaviour differs.

## FIR Filter Structures
- Direct form (tapped delay line): y[n] = Σ_{k=0}^{M} b_k x[n − k] - M delays, M + 1 multipliers, M adders.
- Linear phase structure: exploit symmetry b_k = ±b_{M−k} to halve the number of multipliers by adding samples before multiplication.
- Cascade and frequency-sampling forms are alternatives; the direct form is most common.
- **Exam tip:** draw the direct form for a given H(z) and count multipliers.

## IIR Filter Structures
For H(z) = (Σ b_k z⁻ᵏ)/(1 + Σ a_k z⁻ᵏ):
- Direct Form I: separate all-zero (input) and all-pole (output) sections in cascade - 2M delays.
- Direct Form II (canonic): shared delay line - M delays, minimum storage.
- Transposed form: obtained by reversing all signal flow directions and swapping input/output; same H(z).
- Cascade form: factor H(z) into second-order sections H(z) = Π H_k(z) - better numerical behaviour.
- Parallel form: partial-fraction expansion H(z) = C + Σ H_k(z) - sum of simpler sections.
- **Exam tip:** convert a given H(z) into cascade/parallel form and sketch each structure.

## Multirate Digital Signal Processing
Processing at more than one sampling rate.
- Decimation (down-sampling by M): low-pass filter at π/M to prevent aliasing, then keep every M-th sample: y[n] = v[nM]. Spectrum is stretched by M and scaled.
- Interpolation (up-sampling by L): insert L−1 zeros (spectrum compresses and images appear), then low-pass filter at π/L: y[n] = v[n/L]. Spectrum compressed by L.
- Combined rational rate change L/M: interpolate by L, filter at π/max(L,M), decimate by M.
- Time-domain view: down-sampling discards samples; up-sampling inserts zeros. Frequency-domain view: one expands the spectrum, the other compresses it.

## Anti-aliasing and Anti-imaging Filters
- Anti-aliasing filter: before decimation, removes content above the new Nyquist frequency so it does not fold into the baseband.
- Anti-imaging filter: after interpolation, removes the spectral images created by zero insertion.
- Both are usually sharp low-pass FIR filters; polyphase decomposition lets them run efficiently at the lower rate.
- **Exam tip:** sketch the spectrum at each stage of a decimator and interpolator.

## Quick self-check
1. How many delays does Direct Form II need for an M-th order IIR filter? - M delays (canonic form).
2. What happens to the spectrum when a signal is decimated by 2? - It is stretched by 2 and repeated every 2π, so the band above π/2 aliases unless pre-filtered.
3. Why is a filter needed after interpolation? - Zero insertion creates images of the baseband spectrum that must be removed.

