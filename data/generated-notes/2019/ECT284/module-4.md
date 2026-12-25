# Digital Communication (ECT284) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
When pulses are sent through a band-limited channel they spread and overlap, producing intersymbol interference (ISI). This module develops the Nyquist criterion, raised-cosine pulse shaping, equalisation and the eye diagram used to assess baseband link quality.

## Intersymbol interference
A received pulse train can be written as:

y(t) = Σ ak p(t − kTb) + n(t)

where p(t) is the overall pulse shape (transmitter filter * channel * receiver filter). At sampling instant mTb, the sample is am p(0) + Σk≠m ak p((m−k)Tb) + n(mTb). The second term is ISI: contributions of other symbols to the current decision.

ISI arises from channel bandwidth limitation, imperfect filtering and timing errors. It cannot be removed by simple amplification.

**Exam tip:** Zero ISI requires p(kTb) = 0 for all k ≠ 0.

## Nyquist criterion and pulse shaping
The Nyquist criterion states that zero ISI is achieved if the pulse spectrum satisfies:

Σk P(f + k/Tb) = constant (flat) for |f| ≤ 1/(2Tb)

The minimum bandwidth for binary transmission is B = Rb/2 = 1/(2Tb) (the Nyquist bandwidth), giving a maximum symbol rate of 2B symbols/s. Ideal sinc pulses achieve this but are non-causal and sensitive to timing error.

**Raised-cosine** pulses are practical: with roll-off factor α (0 ≤ α ≤ 1), bandwidth B = (1+α)/(2Tb) and the excess bandwidth is α/(2Tb). α = 0 gives the sinc; α = 1 gives twice the minimum bandwidth with fast decay in time.

**Exam tip:** For α = 0.5 and Rb = 1 Mbit/s, B = 750 kHz.

## Equalisation
An equaliser compensates for channel distortion. Types:
- **Transversal (FIR) equaliser** with tap weights set by the zero-forcing criterion or by minimum mean-square error (MMSE).
- **Decision-feedback equaliser (DFE):** a forward filter plus a feedback filter that cancels ISI from previously detected symbols.
- **Adaptive equalisers** update taps using the LMS algorithm; blind equalisation uses constant modulus or decision-directed updates.
- **Maximum-likelihood sequence estimation (MLSE)** using the Viterbi algorithm gives the best performance at higher complexity.

**Exam tip:** Zero-forcing equalisation restores zero ISI but amplifies noise where the channel response is small; MMSE balances ISI and noise.

## Eye diagram
The eye pattern is the superposition of the received waveform over many symbol intervals.
- **Eye opening** indicates noise margin.
- **Eye width** indicates timing jitter tolerance.
- **Slope of the eye** indicates sensitivity to timing error.
- **Closure** indicates ISI.

A fully closed eye means decisions are unreliable; a wide open eye means a good link.

**Exam tip:** Sketch the eye diagram for a binary NRZ signal and label the best sampling instant (centre of the eye).

## Correlative coding (partial response)
Duobinary coding intentionally introduces controlled ISI (p(kTb) = 1 for k = 0,1) so the pulse spectrum can be shaped to fit a channel with a sharp cut-off. Detection uses a precoder, and the received signal has three levels. It achieves the Nyquist rate with a realisable filter, at the cost of some noise enhancement.

## Quick self-check
1. Define intersymbol interference.
   A: The overlap of energy from neighbouring symbols into the current sampling instant, causing erroneous decisions.
2. State the Nyquist criterion for zero ISI.
   A: The folded pulse spectrum must be constant over |f| ≤ 1/(2Tb).
3. What does a closed eye diagram indicate?
   A: Excessive ISI and/or noise, so the symbol decisions will be unreliable.
