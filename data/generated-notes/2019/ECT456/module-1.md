# Speech and Audio Processing (ECT456) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces how speech is produced and how it is analysed in short time frames: the source/filter model, spectrograms, windowing and the STFT, and the standard time-domain and frequency-domain parameters used in later modules.

## Speech production and the source/filter model
- Speech is produced by airflow from the lungs (power source), the vocal folds (voicing source) and the vocal tract (filter).
- The **source/filter model** treats voiced speech as quasi-periodic glottal pulses at the pitch F0, shaped by the resonances (formants F1, F2, F3) of the vocal tract; unvoiced sounds are modelled as turbulent noise.
- **Pitch** is the fundamental frequency, perceived as intonation; **formants** are the resonant frequencies that determine vowel identity.
- The acoustic theory of speech production (Fant) describes the vocal tract as a time-varying filter excited by glottal or noise sources.

**Exam tip:** Draw the source/filter block diagram and give one example each of voiced and unvoiced excitation.

## Spectrogram and the discrete model
- A **spectrogram** displays time on the x-axis, frequency on the y-axis and intensity as darkness.
- A **narrow-band spectrogram** (long analysis window) resolves the harmonics, showing pitch structure.
- A **wide-band spectrogram** (short window) resolves the formants, showing the vocal-tract response.
- The discrete model samples speech at Fs (typically 8-16 kHz) and assumes each short frame is quasi-stationary.

## Short-time analysis and the STFT
- Speech is non-stationary, so it is analysed in short overlapping frames of about 20-30 ms.
- **Windowing** multiplies each frame by w[n]: rectangular (high spectral leakage), Hamming or Hanning (smooth taper, less leakage), Blackman.
- The **STFT** is X(m, k) = Σ_n x[n]·w[m − n]·e^{−j2πkn/N} - a time-frequency representation whose squared magnitude is the spectrogram.
- Frame length fixes the time-frequency resolution trade-off (uncertainty principle): short windows give good time resolution, long windows good frequency resolution.

## Time-domain and frequency-domain parameters
- **Short-time energy:** E_m = Σ_n (x[n]·w[m − n])² - distinguishes loud voiced segments from silence.
- **Short-time zero-crossing rate:** ZCR = ½·Σ_n |sgn x[n] − sgn x[n−1]| - high for unvoiced or noisy sounds, low for voiced.
- **Autocorrelation (ACF):** R[k] = Σ_n x[n]·x[n+k] - reveals periodicity, with a peak at the pitch period for voiced speech.
- **Filter-bank analysis:** energy in frequency bands, often mel-spaced to mimic auditory processing.
- STFT analysis yields the spectrogram, mel spectrogram and the features used by speech recognisers.

## Quick self-check
1. What does the source/filter model separate? - The excitation (glottal pulses or noise) from the vocal-tract filter.
2. Wide-band versus narrow-band spectrogram? - Wide-band resolves formants; narrow-band resolves harmonics.
3. Which time-domain parameter separates voiced from unvoiced sounds? - The zero-crossing rate (with short-time energy).
