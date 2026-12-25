# Linear Algebra And Calculus (MAT101) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats sequences and infinite series: convergence of sequences and series, geometric and p-series, the comparison, ratio and root tests, alternating series with the Leibnitz test, and the distinction between absolute and conditional convergence.

## Convergence of Sequences and Series
- A sequence {aₙ} converges to L if for every ε > 0 there is N with |aₙ − L| < ε for n > N.
- A series Σ aₙ converges if its partial sums Sₙ = a₁ + … + aₙ approach a finite limit.
- **Necessary condition:** if Σ aₙ converges then aₙ → 0. The converse fails (harmonic series).
- A series diverges if its terms do not tend to zero (nth-term test for divergence).

## Geometric and p-Series
- **Geometric series** Σ a rⁿ converges to a/(1 − r) when |r| < 1 and diverges for |r| ≥ 1.
- **p-series** Σ 1/nᵖ converges when p > 1 and diverges when p ≤ 1 (p = 1 is the harmonic series).
These are the standard comparison benchmarks.

## Comparison Tests
- **Direct comparison:** if 0 ≤ aₙ ≤ bₙ for large n: Σ bₙ convergent ⇒ Σ aₙ convergent; Σ aₙ divergent ⇒ Σ bₙ divergent.
- **Limit comparison:** with positive terms and L = lim aₙ/bₙ, 0 < L < ∞, both series behave alike.
Example: Σ k/(k+1) diverges since its terms tend to 1 ≠ 0.

## Ratio and Root Tests
- **Ratio test:** L = lim |aₙ₊₁/aₙ|: converges if L < 1, diverges if L > 1, inconclusive if L = 1.
- **Root test:** L = lim |aₙ|^{1/n}, with the same conclusions.
- Example: for Σ kᵏ/k!, the ratio ((k+1)ᵏ⁺¹/(k+1)!) ÷ (kᵏ/k!) = (1 + 1/k)ᵏ → e > 1, so the series diverges; for Σ xᵏ/k! the ratio → 0, so it converges for every x.

## Alternating Series and the Leibnitz Test
For Σ (−1)ⁿ aₙ with aₙ > 0, if (i) aₙ is decreasing and (ii) lim aₙ = 0, the series converges. The error after n terms is bounded by the next term aₙ₊₁. Example: Σ (−1)ⁿ⁻¹/n converges (alternating harmonic series) to ln 2.

## Absolute and Conditional Convergence
- If Σ |aₙ| converges, then Σ aₙ converges **absolutely** (all rearrangement and comparison tests then apply).
- If Σ aₙ converges but Σ |aₙ| diverges, it converges **conditionally** - e.g. Σ (−1)ⁿ⁻¹/n.
- Test |aₙ| with ratio/root tests first: absolute convergence is stronger and implies convergence.

**Exam tip:** When asked whether an alternating series is absolutely convergent, conditionally convergent or divergent, test Σ|aₙ| first, then apply Leibnitz.

## Quick self-check
1. *When does the ratio test fail to decide?* - When L = 1, e.g. for p-series.
2. *State the Leibnitz test conditions.* - Terms alternate in sign, decrease in magnitude, and tend to zero.
3. *Differentiate absolute and conditional convergence.* - Absolute: Σ|aₙ| converges; conditional: Σaₙ converges but Σ|aₙ| does not.
