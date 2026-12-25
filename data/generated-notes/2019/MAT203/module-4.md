# Discrete Mathematical Structures (MAT203) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module solves counting problems that depend on earlier terms. It introduces ordinary and exponential generating functions with their calculation techniques, then solves first- and second-order linear recurrence relations, homogeneous and nonhomogeneous.

## Generating functions: definitions and examples
For a sequence a₀, a₁, a₂, ..., the ordinary generating function (OGF) is G(x) = Σ_{n≥0} a_n x^n.
- The sequence is encoded as coefficients - algebraic operations on G mirror operations on the sequence.
- Examples: 1,1,1,... → 1/(1-x); a_n = c^n → 1/(1-cx); a_n = n → x/(1-x)².
- The coefficient functional [x^n]G(x) recovers a_n.
**Exam tip:** State the OGF definition, then quote standard expansions - most exam problems reduce to them.

## Calculation techniques
- **Shifting:** xG(x) = Σ a_n x^(n+1), so multiplication by x shifts the sequence.
- **Scaling:** G(cx) replaces a_n by c^n a_n.
- **Convolution:** if H = G·F, then h_n = Σ_{k=0..n} a_k b_(n-k).
- **Differentiation:** xG'(x) = Σ n a_n x^n, useful for sequences with n factors.
- **Partial fractions** extract the coefficients of a rational G(x).
**Exam tip:** Practice the product/convolution rule - it is the engine of recurrence solving.

## Exponential generating function
The exponential generating function (EGF) of a sequence is E(x) = Σ a_n x^n/n!.
- Suited to permutations and labelled structures: choosing n objects from n with order gives factorials naturally.
- Examples: 1,1,1,... → e^x; n! → 1/(1-x); derangements D_n → e^(-x)/(1-x).
- Product rule: EGF of a combinatorial product gives binomial convolution.
**Exam tip:** Prefer EGF when the problem counts arrangements or labelled objects, OGF when it counts selections.

## First-order linear recurrences
Form: a_n = c·a_(n-1) + d (constant coefficients).
- Homogeneous (d = 0): a_n = c^n a₀.
- Nonhomogeneous: particular solution a_n* = d/(1-c) when c ≠ 1; general a_n = A c^n + d/(1-c), with A from a₀.
- Generating-function route: (1-cx)G(x) = a₀ + dx/(1-x), then expand.
- Example: a_n = 2a_(n-1) + 1, a₀ = 0 → a_n = 2^n - 1.
**Exam tip:** Always verify by substituting back and matching the initial condition.

## Second-order homogeneous recurrences
Form: a_n = p a_(n-1) + q a_(n-2), with characteristic equation r² - pr - q = 0.
- Distinct real roots r₁, r₂: a_n = A r₁^n + B r₂^n.
- Repeated root r: a_n = (A + Bn) r^n.
- Complex roots α ± iβ: a_n = R^n(C cos nθ + D sin nθ).
- Example: Fibonacci F_n = F_(n-1) + F_(n-2), roots φ, ψ → F_n = (φ^n - ψ^n)/√5.
**Exam tip:** Write the characteristic equation first; the rest is algebra plus initial conditions.

## Nonhomogeneous second-order recurrences
Form: a_n = p a_(n-1) + q a_(n-2) + f(n).
- General solution = complementary (homogeneous) solution + particular solution.
- Guess the particular form from f(n): constant for constant f, An + B for linear f, A·s^n for exponential f (adjust if s is a root).
- Determine constants using the two initial conditions.
- Example: a_n - a_(n-1) = n: particular solution of quadratic form.
**Exam tip:** If the guess duplicates a homogeneous solution, multiply it by n - the standard fix.

## Quick self-check
1. **OGF of the Fibonacci sequence?** x/(1-x-x²).
2. **EGFs are preferred for which counts?** Arrangements of labelled objects (permutations).
3. **Solve a_n = 3a_(n-1), a₀ = 2.** a_n = 2·3^n.
