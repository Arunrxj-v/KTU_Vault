# Speech and Audio Processing (ECT456) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the classic speech parameterisation pipeline: MFCC computation, pitch estimation with autocorrelation and AMDF, cepstral analysis for pitch and formants, and linear predictive coding solved with the Levinson-Durbin recursion.

## MFCC computation
The mel-frequency cepstral coefficients are computed as:
1. Pre-emphasis, framing and windowing.
2. FFT and power spectrum.
3. Mel filter bank - triangular filters spaced on the mel scale m = 2595·log10(1 + f/700).
4. Logarithm of the filter-bank energies.
5. DCT to decorrelate: c_i = Σ_k log(E_k)·cos(πi(k − 0.5)/K); keep coefficients 1 to 13.

Delta and delta-delta features add dynamics, and cepstral mean normalisation removes channel effects.

**Exam tip:** Remember the order of the pipeline - the DCT is the last step, applied to log mel energies, not to the spectrum itself.

## Pitch estimation - ACF and AMDF
- **Autocorrelation:** the peak at a lag equal to the pitch period gives F0 = Fs/T0; search only the plausible range (about 60-400 Hz).
- **AMDF (average magnitude difference function):** D[k] = Σ_n |x[n] − x[n+k]|; minima occur at the pitch period. It needs no multiplications, so it is cheap, and its minima are sharp.
- Both methods are confused by octave errors; pre-processing (low-pass filtering, centre clipping) and post-processing (pitch tracking) reduce them.
- Pitch decisions are smoothed across frames in a pitch tracker.

## Cepstral analysis
- The **cepstrum** is the inverse Fourier transform of the log spectrum, separating the slow vocal-tract envelope from the fast harmonic structure of the source.
- **Pitch estimation:** a strong peak appears at the pitch quefrency T0 = 1/F0.
- **Formant estimation:** the low-quefrency part of the cepstrum (liftering) gives the vocal-tract response, whose spectral peaks are the formants.

## LPC analysis and Levinson-Durbin
- The LPC model predicts x[n] ≈ Σ_{k=1}^{p} a_k·x[n−k] + e[n], so the vocal tract is modelled by the all-pole filter H(z) = 1/(1 − Σ a_k·z^{−k}).
- The coefficients minimise the prediction error power.
- **Autocorrelation method:** multiplying the error by x[n−j] and summing gives the normal equations R·a = r, where R is a Toeplitz autocorrelation matrix.
- **Levinson-Durbin algorithm:** solves the Toeplitz system in O(p²) using a recursive update; it also produces the reflection coefficients and the prediction error at each order.
- Typically p ≈ 10-12 for 8-10 kHz speech. LPC is used in speech coding (LPC-10, CELP), formant estimation and feature extraction.

## Quick self-check
1. What are the final features of the MFCC pipeline? - The low-order DCT coefficients of the log mel filter-bank energies.
2. Why is AMDF cheaper than ACF? - It uses magnitudes and differences instead of multiplications.
3. What does Levinson-Durbin compute? - LPC coefficients from the Toeplitz normal equations in O(p²).
