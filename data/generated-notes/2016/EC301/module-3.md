# Digital Signal Processing (EC301) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the realization of discrete-time systems as block diagrams and signal flow graphs (FIR and IIR structures), followed by multirate processing - decimation and interpolation with their time- and frequency-domain interpretations.

## Realization basics
- A **block diagram** uses adders, multipliers and delay elements; a **signal flow graph** is the same with branches carrying transmittances - transpose it to get an alternative structure.
- Structures differ in the number of multiplications, memory, and sensitivity to coefficient quantization.

## FIR filter structures
- For `H(z) = Σ_{k=0}^{M} h[k] z^{−k}`, the **direct form** taps the tapped delay line with coefficients `h[k]`; it needs M multiplications and M delays.
- **Linear-phase FIR:** exploiting `h[n] = ±h[N−1−n]` halves the multipliers - a favourite exam point.
- **Cascade form:** factor `H(z)` into second-order sections for better coefficient sensitivity.

## IIR filter structures
For `H(z) = (Σ_{k=0}^{M} bk z^{−k}) / (1 + Σ_{k=1}^{N} ak z^{−k})`:
- **Direct Form I:** separate delay lines for numerator and denominator; `M + N` delays.
- **Direct Form II (canonic):** a single delay line of `max(M, N)` delays - canonical in delay.
- **Transposed Direct Form:** obtained by transposing the signal flow graph - same transfer function, different round-off behaviour.
- **Cascade form:** product of first/second-order sections - least sensitive to coefficient quantization.
- **Parallel form:** sum of sections - convenient for parallel hardware.
- **Exam tip:** "canonic" means minimum number of delays; but you can draw the same H(z) in several forms and they are all correct if the transfer function matches.

## Multirate processing - decimation
- **Decimation by D:** filter with an anti-aliasing low-pass (cut-off `π/D`), then downsample: `y[m] = x[mD]`.
- Time domain: only every D-th sample remains. Frequency domain: the spectrum expands by D and repeats - `Y(e^{jω}) = (1/D) Σ X(e^{j(ω−2πk)/D})`.
- Without the anti-aliasing filter, high-frequency content folds into the baseband.
- **Example:** speech sampled at 8 kHz decimated by 2 → 4 kHz, with an anti-aliasing filter below 2 kHz.

## Multirate processing - interpolation
- **Interpolation by L:** insert `L − 1` zeros (upsampling), then filter with an anti-imaging low-pass with cut-off `π/L` and gain L.
- Time domain: zero insertion raises the sample rate; the filter fills in the missing values.
- Frequency domain: `Y(e^{jω}) = X(e^{jωL})` for the upsampler - the spectrum compresses and images appear at multiples of `2π/L`; the anti-imaging filter removes them.
- Combined **rational sampling rate change** L/D: interpolate, then decimate, sharing one filter at cut-off `min(π/L, π/D)`.

## Quick self-check
1. Which IIR structure is canonic in delay? - Direct Form II.
2. What filter is needed before a downsampler? - An anti-aliasing low-pass with cut-off `π/D`.
3. What happens to the spectrum after upsampling by L? - It is compressed by L: `X(e^{jωL})`, creating images at `2πk/L`.
