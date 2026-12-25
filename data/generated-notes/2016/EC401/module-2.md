# INFORMATION THEORY & CODING (EC401) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats channel models and capacity: discrete memoryless channels, the BSC and BEC, channel codes and rates, Shannon's channel coding theorem, continuous channels with power constraints, differential entropy, and the Shannon-Hartley theorem with its engineering inferences.

## Discrete Memoryless Channels and Capacity
A discrete memoryless channel (DMC) is defined by input alphabet X, output alphabet Y and transition probabilities p(y|x), with independent use on each symbol. Its capacity is:
C = max_{p(x)} I(X;Y).
Capacity is the maximum rate at which information can be transmitted with arbitrarily small error probability.

## Binary Symmetric Channel (BSC)
Crossover probability p flips each bit. Capacity: C = 1 - H(p) bits per channel use, where H(p) = -p log p - (1-p) log(1-p). C is 1 bit for p = 0 or 1 and 0 at p = 0.5.

## Binary Erasure Channel (BEC)
Each bit is erased with probability α and received correctly otherwise. Capacity: C = 1 - α bits per use, achieved by the uniform input; the intuition is that only a fraction (1-α) of the bits arrive.

## Channel Codes and Rate
A channel code of length n with M messages has rate R = (log₂ M)/n bits per use. Shannon's channel coding theorem: for any R < C there exists a sequence of codes with error probability → 0 (achievability), and for R > C the error probability cannot be made arbitrarily small (converse). Operationally, C is the maximum reliable transmission rate.

## AWGN Channels and Power Constraints
The additive white Gaussian noise channel is Y = X + Z with Z ~ N(0, σ²). For continuous inputs with average power constraint E[X²] ≤ P, capacity is:
C = ½ log₂(1 + P/σ²) bits per use.

## Differential Entropy
h(X) = -∫ f(x) log₂ f(x) dx.
For a Gaussian variable: h(X) = ½ log₂(2πe σ²).
Relation to discrete entropy: for a quantised version of X with bin width Δ, H(XΔ) + log₂ Δ → h(X) as Δ → 0. Differential entropy may be negative and is not invariant to scaling.

## Shannon-Hartley Theorem
For a bandlimited channel of bandwidth W with signal power S and noise power spectral density N0 (noise power N = N0W):
C = W·log₂(1 + S/N) bits/s.
This follows from the AWGN capacity with P = S and σ² = N0W, in 2W dimensions per second. Proof outline: apply the Gaussian capacity formula per dimension and the power constraint over the band.

## Inferences from Shannon-Hartley
- Spectral efficiency η = C/W = log₂(1 + SNR).
- Energy per bit: Eb/N0; the SNR per bit relation is η = log₂(1 + η·Eb/N0).
- In the power-limited region (low SNR), C ≈ (S/N0)·log₂ e - capacity grows with power, not bandwidth.
- In the bandwidth-limited region (high SNR), C ≈ W·log₂(S/N) - capacity grows with bandwidth.
- Shannon limit: as η → 0, Eb/N0 → ln 2 = -1.59 dB, the minimum energy per bit for reliable communication.
- Ultimate Shannon limit: this -1.59 dB bound is absolute - no coding scheme can operate reliably below it, irrespective of how much bandwidth is used.

## Quick self-check
1. What is the capacity of a BSC with p = 0.5? - Zero bits per use.
2. What is the capacity of a BEC with erasure probability α? - 1 − α.
3. What is the Shannon limit for Eb/N0? - ln 2 ≈ −1.59 dB as spectral efficiency approaches zero.
