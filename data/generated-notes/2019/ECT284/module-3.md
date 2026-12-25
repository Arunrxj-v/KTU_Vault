# Digital Communication (ECT284) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module describes how bits are impressed on a carrier: amplitude-shift keying, frequency-shift keying, phase-shift keying and quadrature amplitude modulation. It emphasises signal-space representations and the bit-error performance in AWGN.

## Binary modulation schemes
- **ASK (OOK):** s(t) = m(t) cos(2πfct), with m(t) ∈ {0,1}. Simple (envelope detection) but poor in noise; bandwidth 2Rb.
- **FSK:** two carriers f1 and f2 represent 0 and 1; constant envelope, good in non-linear channels. With coherent detection the error probability is Q(√(Eb/N0)) like ASK but with a wider bandwidth; non-coherent FSK is Q-exponential and needs about 3 dB more.
- **BPSK:** s(t) = ±Ac cos(2πfct); the two signals differ by 180°. It has the best error performance of the binary schemes: Pb = Q(√(2Eb/N0)); bandwidth 2Rb.
- **DPSK:** data is encoded in phase changes, allowing non-coherent detection at a small (≈1-3 dB) penalty.

**Exam tip:** Q(x) ≈ 0.5 erfc(x/√2); for BPSK at Eb/N0 = 8.4 dB, Pb ≈ 10^-4.

## M-ary modulation
M-ary schemes send log2 M bits per symbol, increasing the symbol duration and reducing bandwidth for a given bit rate.

- **M-ary PSK:** signal points on a circle; M-ary FSK: orthogonal tones; **QAM**: combined amplitude and phase, e.g. 16-QAM carries 4 bits/symbol with a rectangular constellation.

For M-ary signalling at a given Eb/N0, error probability increases with M, but bandwidth efficiency Rb/B = log2 M/2 increases for M-ary PSK/QAM. There is a trade-off between power efficiency and bandwidth efficiency.

**Exam tip:** 16-QAM requires about 4 dB more Eb/N0 than QPSK for the same BER; 64-QAM needs another ~6 dB.

## Signal space representation
Any set of signals can be represented as vectors in an orthonormal basis (Gram-Schmidt). For binary antipodal signals the distance is 2√Eb, and the error probability depends on the distance between points relative to the noise variance:

Pb = Q(d/2σ)

where d is the distance between signal points. This geometric view makes it easy to compare schemes and to sketch constellations.

**Exam tip:** Draw the BPSK constellation as points at ±√Eb on one axis; QPSK as four points with half the distance for the same energy per symbol.

## Bandwidth efficiency
Bandwidth efficiency η = Rb/B (bits/s/Hz). For rectangular pulses, BPSK uses 2Rb of null-to-null bandwidth (η = 0.5), QPSK 1 bit/s/Hz, 16-QAM 2 bits/s/Hz. Raised-cosine shaping improves these figures by reducing the excess bandwidth.

## Practical receivers
A coherent receiver consists of a mixer with a recovered carrier, a matched filter, and a sampler/decision device. Carrier recovery uses squaring loops (BPSK), Costas loops (QPSK), or pilot symbols; timing recovery uses a maximum-likelihood approach or an early-late gate. Non-coherent receivers use envelope or differential detection.

## Quick self-check
1. Which binary scheme has the best power efficiency?
   A: BPSK (coherent), with Pb = Q(√(2Eb/N0)).
2. How many bits per symbol does 16-QAM carry?
   A: 4 bits.
3. What is the trade-off in M-ary modulation?
   A: Higher M gives better bandwidth efficiency but worse error performance for the same Eb/N0.
