# Stochastic Processes For Communication (ECT294) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module applies the theory to the two problems that dominate communication engineering: describing noise and detecting signals in it. It also introduces estimation and the fundamentals of information-theoretic reasoning about random sources.

## Gaussian noise
Thermal noise is modelled as a zero-mean, stationary Gaussian process with flat PSD over the band of interest: SN(f) = N0/2 (two-sided), or N0 one-sided. Its samples are jointly Gaussian and independent when separated by more than the correlation time. Through a filter of bandwidth B, the noise power is N0B.

The Gaussian model is justified by the central limit theorem: noise is the sum of many independent microscopic contributions. It is also the worst-case noise for a given power in many communication settings, which makes Gaussian analyses conservative.

**Exam tip:** Noise power in dBm: N = 10 log10(kTB) + 30 + NF for an amplifier with noise figure NF.

## Narrowband noise revisited
A narrowband Gaussian noise around fc is written as:

n(t) = nc(t)cos(2πfct) − ns(t)sin(2πfct)

where nc and ns are independent low-pass Gaussian processes with the same PSD as the baseband equivalent. The envelope is Rayleigh and the phase uniform. After passing a sine wave plus noise through a bandpass filter, the envelope follows a Rician distribution:

fR(r) = (r/σ²) exp[−(r² + A²)/(2σ²)] I0(Ar/σ²)

where A is the sine amplitude. For A = 0 it reduces to Rayleigh; for large A it approaches Gaussian.

**Exam tip:** The Rician K-factor is A²/(2σ²), the ratio of specular to scattered power.

## Detection of signals in noise
Binary hypothesis testing: H0 (noise only) vs H1 (signal + noise). The likelihood-ratio test is optimal (Neyman–Pearson):

Λ(r) = f(r|H1)/f(r|H0) > η → decide H1

For equally likely hypotheses and Gaussian noise, the optimal receiver is a matched filter followed by a threshold. Its performance is described by the error probability Q(√(2Eb/N0)) for antipodal signalling. The matched filter impulse response is h(t) = s(T−t) and the maximum SNR at t = T is 2E/N0.

**Exam tip:** Sketch the conditional densities under H0 and H1; the threshold is where they cross (equal priors), and the error area is the shaded tails.

## Estimation
When a parameter θ (amplitude, phase, delay) is unknown, it must be estimated before detection. Maximum likelihood estimation picks the value maximising the likelihood; the Cramér–Rao bound gives the minimum variance of any unbiased estimator. The matched-filter output peak provides delay estimates; a PLL provides phase estimates.

## Entropy and information
For a discrete source with probabilities pi, the entropy H = −Σ pi log2 pi (bits/symbol) measures average information. The source coding theorem says a source can be compressed to at least H bits/symbol; channel capacity C = max I(X;Y) is the maximum reliable rate. For an AWGN channel, C = B log2(1 + S/N) (Shannon–Hartley).

**Exam tip:** Entropy is maximised by a uniform distribution over the alphabet.

## Quick self-check
1. Why is thermal noise modelled as Gaussian?
   A: It is the sum of many independent random electron contributions, so the central limit theorem applies.
2. What receiver maximises SNR for a known signal in white noise?
   A: The matched filter, sampled at the end of the symbol interval.
3. State the Shannon–Hartley capacity formula.
   A: C = B log2(1 + S/N) bit/s for an AWGN channel.
