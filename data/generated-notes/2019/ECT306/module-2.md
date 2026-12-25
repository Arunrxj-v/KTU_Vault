# Information Theory & Coding (ECT306) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats channel capacity for discrete memoryless channels (BSC and BEC), Shannon's channel coding theorem, continuous AWGN channels with power constraints, differential entropy, and the Shannon–Hartley theorem with its practical inferences.

## Discrete memoryless channels
- A DMC is defined by input alphabet X, output alphabet Y and transition probabilities p(y|x), used without memory.
- A channel code of rate R = (log2 M)/n maps M messages to n-symbol codewords; decoding assigns received words to messages.
- Capacity: C = max over p(x) of I(X;Y), the maximum mutual information over input distributions.

## BSC and BEC capacity
- **Binary symmetric channel:** crossover probability p; C = 1 − H(p) bits per use, achieved by a uniform input. For p = 0.5, C = 0; for p = 0 or 1, C = 1.
- **Binary erasure channel:** erasure probability α; C = 1 − α bits per use, achieved by a uniform input; the erasure symbol says "no information", so a fraction α is simply lost.
- Capacity is the maximum reliable rate, not a promise of zero errors at finite block length.

## Shannon's channel coding theorem
- **Achievability:** for any R < C, there exist codes of block length n whose maximum error probability tends to 0 as n grows (random coding and typical-set argument).
- **Converse:** for R > C, the error probability cannot be made arbitrarily small.
- **Operational meaning:** C is the sharp threshold between reliable and unreliable communication; it is a supremum over input distributions and does not depend on the code structure.

**Exam tip:** State both directions and note that the proof is existential (random coding), not constructive; that is why practical codes (LDPC, turbo) are designed to approach capacity.

## AWGN channels and differential entropy
- AWGN: y = x + z, with z ~ N(0, σ²) independent of x; continuous input and output.
- **Average power constraint:** E[X²] ≤ P; noise power N = σ².
- **Differential entropy:** h(X) = −∫ f(x)·log2 f(x) dx, which can be negative, unlike discrete entropy.
- Gaussian: h(X) = ½·log2(2πe·σ²) when X ~ N(0, σ²).
- Relation to discrete entropy: for a quantised version X_Δ with bin width Δ, H(X_Δ) + log2 Δ → h(X) as Δ → 0.
- For fixed variance the Gaussian has maximum differential entropy: h(X) ≤ ½·log2(2πe·Var(X)).

## Shannon–Hartley theorem
- With bandwidth B, signal power S = P and noise power N = N0·B: C = B·log2(1 + S/N) bits/s.
- Derivation: maximise I(X;Y) with a Gaussian input; I = h(Y) − h(Y|X) = h(Y) − h(Z) = ½·log2(1 + P/(N0B)) per channel use; with 2B uses per second for a band-limited channel this gives C = B·log2(1 + S/N).
- **Inferences:**
  - For small S/N, C ≈ B·(S/N)·log2 e, so capacity is proportional to bandwidth times SNR (power-limited).
  - For large S/N, C grows only logarithmically with power (bandwidth-limited).
  - **Spectral efficiency** η = C/B = log2(1 + S/N); the required Eb/N0 = (2^η − 1)/η.
  - As η → 0 (infinite bandwidth), Eb/N0 → ln 2 = −1.59 dB, the **Shannon limit**; the **ultimate Shannon limit** refers to this asymptotic bound for reliable communication.

## Quick self-check
1. Give the capacity of a BSC with crossover 0.1. — C = 1 − H(0.1) ≈ 0.531 bits per use.
2. Write the Shannon–Hartley formula. — C = B·log2(1 + S/N).
3. Why can differential entropy be negative? — Because a continuous density can be concentrated in a region smaller than unit volume.
