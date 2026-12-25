# Speech and Audio Processing (ECT456) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies the analysis tools to three applications: speech enhancement and coding, and speaker and language recognition. It connects signal-processing methods to the machine-learning models used in modern recognition systems.

## Speech enhancement
- **Spectral subtraction:** estimate the noise magnitude spectrum from a silence segment, subtract it from the noisy magnitude, and keep the noisy phase. It is simple but produces "musical noise" artefacts.
- **Spectral filtering:** a Wiener filter H = S_xx/(S_xx + S_nn) or a post-filter smooths the estimate.
- **Harmonic filtering:** a comb filter matched to the pitch harmonics removes noise between harmonics in voiced speech while protecting the speech.
- **Parametric resynthesis:** analyse (LPC or sinusoidal), modify the parameters, and resynthesise - for example noise reduction applied to the LPC excitation.

## Speech coding
- Fundamentals: remove redundancy (prediction, quantisation, entropy coding) and shape the quantisation noise according to masking, balancing bitrate against quality.
- Classes of coders:
  - **Time-domain** - ADPCM; CELP (analysis-by-synthesis with LPC plus a codebook excitation).
  - **Spectral-domain** - sub-band and transform coders.
  - **Vocoders** - fully parametric models such as the LPC vocoder: low bitrate but synthetic quality.
- **Sub-band coding:** split the signal into bands, then quantise each band according to its perceptual importance (e.g. G.722).
- **Adaptive transform coding:** adaptive bit allocation across transform (DCT) coefficients.
- **Phase vocoder:** uses STFT phase evolution to change time scale or pitch while preserving the spectral envelope.

**Exam tip:** Place CELP in the time-domain class and explain its analysis-by-synthesis loop in one line.

## Speaker and language recognition
- **Speaker recognition:** verification is a 1-to-1 claim check, identification a 1-to-N search.
- Models: GMM-UBM and i-vectors historically, x-vectors and deep neural embeddings now.
- The verification score is a log-likelihood ratio, Λ = log p(x|H1) − log p(x|H0), thresholded and evaluated with a DET curve or equal error rate.
- **Language identification:** implicit models use acoustic features directly; explicit models use phonotactics (phone recognition plus n-grams). Machine-learning models (GMM, TDNN, end-to-end networks) map an utterance to a language.

## Quick self-check
1. What artefact does spectral subtraction introduce? - Musical noise.
2. Speaker verification versus identification? - Verification checks one claimed identity; identification chooses among many.
3. What excitation does a CELP coder use? - A codebook of stored excitation vectors chosen by analysis-by-synthesis.
