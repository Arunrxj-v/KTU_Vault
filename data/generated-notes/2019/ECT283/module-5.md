# Analog Communication (ECT283) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module analyses how noise affects AM, DSB-SC, SSB and FM receivers, introduces the figure of merit used to compare them, and discusses the threshold effect and the design choices that follow.

## Noise in baseband and AM
For an input signal of power Si and white noise of one-sided PSD N0 over bandwidth B, the input SNR is:

(SNR)i = Si / (N0B)

In a coherent receiver the output noise bandwidth is set by the low-pass filter (fm). For full-carrier AM with envelope detection:

(SNR)o ≈ [μ²/(2+μ²)] (SNR)i

so a 100% modulated AM has at best a 3 dB loss relative to the ideal, because half the transmitted power is wasted in the carrier. For DSB-SC the figure of merit is 1 (2 in some textbook conventions depending on sideband power definitions), and SSB also achieves a figure of merit of 1.

**Exam tip:** Figure of merit = (SNR)o/(SNR)i at the same noise bandwidth. DSB-SC and SSB are about 3 dB better than AM at μ = 1.

## Noise in FM
For wideband FM with a sinusoidal message, the output SNR can be approximated by:

(SNR)o ≈ 3 β² (β+1) (SNR)i / 2

or, ignoring the β+1 term, roughly 3β²/2 times better than AM. This improvement comes from the bandwidth expansion of FM (the "FM gain"), and the noise power at the output rises with the square of the modulating frequency (the **FM noise triangle**, triangular noise PSD).

**Exam tip:** Pre-emphasis/de-emphasis flatten the output noise spectrum and improve the perceived SNR by 10-20 dB in FM broadcast.

## Threshold effect
FM demodulators show a sharp knee: above a threshold input SNR the output is clean and improves with β; below it the output is dominated by impulsive noise and the SNR collapses. The threshold is about 8-10 dB for a conventional discriminator and a few dB lower with a PLL detector. AM has no comparable threshold because envelope detection degrades gracefully.

**Exam tip:** This is why FM is used only where the received signal is strong enough; capture ratio describes the suppression of a weaker co-channel signal.

## Comparison of analog systems
- **AM:** simple, low cost, poor power and noise performance; bandwidth 2fm.
- **DSB-SC:** all power in the sidebands but needs coherent detection; bandwidth 2fm.
- **SSB:** half the bandwidth of DSB, good power efficiency, needs coherent detection; used in HF links.
- **FM:** wide bandwidth, excellent noise performance above threshold, constant envelope; used for high quality audio and two-way radio.

**Exam tip:** A typical exam question asks you to derive (SNR)o for AM and FM and compare; quote the figure of merit and state the bandwidth assumptions.

## Practical considerations
Noise in receivers also arises from the antenna, the mixer and the IF amplifier; Friis' formula shows that the first stage dominates the overall noise figure. Low-noise amplifiers and good image rejection are therefore more valuable than gain in later stages. In link budgets, the received power is compared with the noise floor kTB to obtain the available SNR.

## Quick self-check
1. What is the figure of merit of an envelope-detector AM receiver at μ = 1?
   A: About 1/3 (in dB, −4.8 dB), because the carrier wastes power.
2. Why does FM noise power rise with modulating frequency?
   A: Differentiation in the demodulator amplifies high-frequency noise components, producing the triangular noise spectrum.
3. What is the FM threshold effect?
   A: Below a certain input SNR the demodulator output becomes impulsive and the output SNR collapses rapidly.
