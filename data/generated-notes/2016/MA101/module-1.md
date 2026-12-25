# Calculus (MA101) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces infinite series - geometric and harmonic series, convergence and the comparison, ratio and root tests, alternating series and the Leibnitz test, absolute convergence, Maclaurin and Taylor series, and radius of convergence.

## Infinite series and convergence
A series Σaₙ has partial sums Sₙ = a₁ + a₂ + ... + aₙ. The series **converges** if the sequence Sₙ has a finite limit; otherwise it **diverges**. If Σaₙ converges then aₙ → 0, but the converse is false - the harmonic series has terms tending to zero yet diverges.

## Geometric and harmonic series
- **Geometric series:** Σ ar^(n−1) = a/(1 − r) when |r| < 1; diverges when |r| ≥ 1.
- **Harmonic series:** Σ 1/n diverges (often shown by grouping terms: 1/2 + (1/3+1/4) + (1/5+...+1/8) + ... exceeds 1/2 + 1/2 + 1/2 + ...). More generally Σ 1/n^p converges iff p > 1.

## Convergence tests (without proof)
- **Comparison test:** if 0 ≤ aₙ ≤ bₙ and Σbₙ converges, then Σaₙ converges; if Σaₙ diverges and aₙ ≤ bₙ, then Σbₙ diverges.
- **Limit comparison:** with aₙ, bₙ > 0 and lim aₙ/bₙ = c > 0, both series behave alike.
- **Ratio test:** let L = lim |aₙ₊₁/aₙ|. If L < 1 the series converges absolutely; if L > 1 it diverges; L = 1 is inconclusive.
- **Root test:** let L = lim |aₙ|^(1/n); same conclusions as the ratio test.

## Alternating series and Leibnitz test
An alternating series is Σ(−1)^n bₙ with bₙ > 0. The **Leibnitz test** says it converges if (i) bₙ decreases (bₙ₊₁ ≤ bₙ) and (ii) lim bₙ = 0. Example: Σ(−1)^(n−1)/n converges (to ln 2); Σ(−1)^(n−1) 1/√n also converges, though slowly.

## Absolute convergence
Σaₙ is **absolutely convergent** if Σ|aₙ| converges; absolute convergence implies convergence. If Σaₙ converges but Σ|aₙ| diverges, it is conditionally convergent (e.g., Σ(−1)^(n−1)/n). Absolutely convergent series can be rearranged freely; conditionally convergent ones cannot.

## Maclaurin and Taylor series
If f has derivatives of all orders, its **Taylor series** about x = a is

**f(x) = Σ f⁽ⁿ⁾(a)(x − a)ⁿ/n!**

and the **Maclaurin series** is the special case a = 0:

**f(x) = Σ f⁽ⁿ⁾(0) xⁿ/n!**

Examples: eˣ = Σ xⁿ/n!; sin x = x − x³/3! + x⁵/5! − ...; cos x = 1 − x²/2! + ...; 1/(1 − x) = Σ xⁿ for |x| < 1; ln(1 + x) = x − x²/2 + x³/3 − ...

## Radius of convergence
A power series Σcₙ(x − a)ⁿ converges for |x − a| < R and diverges for |x − a| > R, where R is the radius of convergence. Find it by the ratio test: R = lim |cₙ/cₙ₊₁| (when the limit exists); endpoints x = a ± R must be checked separately.

**Exam tip:** For power-series problems, apply the ratio test to the terms including x, then test both endpoints for absolute/conditional convergence.

## Quick self-check
1. Does Σ1/n² converge? Yes - a p-series with p = 2 > 1 (comparison test).
2. What does the Leibnitz test require? Terms bₙ decreasing to zero.
3. State the Maclaurin series of eˣ. Σ xⁿ/n!, valid for all x.
