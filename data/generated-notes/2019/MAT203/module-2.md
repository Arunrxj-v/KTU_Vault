# Discrete Mathematical Structures (MAT203) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops combinatorial counting. It covers the sum and product rules, permutations and combinations (with and without repetition), the binomial theorem, the pigeonhole principle, inclusion-exclusion and derangements.

## Rules of sum and product
- **Sum rule:** if a task can be done in m ways or in n disjoint ways, total = m + n (choice between alternatives).
- **Product rule:** if a task has m ways followed by n ways, total = m × n (sequence of stages).
- Example: 3 shirts and 4 trousers give 12 outfits (product); a 3-item menu with 2 soups or 4 salads gives 6 starters (sum).
**Exam tip:** Decide consciously whether the cases are disjoint (sum) or sequential (product) - the commonest error is using the wrong rule.

## Permutations
An arrangement of r objects chosen from n distinct objects where order matters: P(n,r) = n!/(n-r)!.
- With repetition allowed: n^r arrangements.
- Circular permutations of n objects: (n-1)!; with a bracelet/necklace, divide by 2 for reflection.
- Example: words from "KTU" of length 2: 3×2 = 6.
**Exam tip:** Look for the words "arrange", "order", "rank" → permutation; "select", "committee" → combination.

## Combinations
A selection of r objects from n where order does not matter: C(n,r) = n!/(r!(n-r)!).
- Symmetry: C(n,r) = C(n,n-r); Pascal's identity C(n,r) = C(n-1,r-1) + C(n-1,r).
- Splitting into groups: n!/(n₁!n₂!...) for labelled group sizes.
- Standard result: total subsets of an n-set = 2^n = Σ C(n,r).
**Exam tip:** When a problem says "at least k", either sum C(n,r) for r ≥ k or subtract the complement from 2^n.

## The Binomial theorem
For any real x, y and positive integer n: (x+y)^n = Σ_{r=0..n} C(n,r) x^(n-r) y^r.
- The coefficient of x^(n-r)y^r is C(n,r) - useful for finding a particular term.
- Setting x = y = 1 gives ΣC(n,r) = 2^n; setting y = -1 gives the alternating sum 0 for n > 0.
**Exam tip:** "Find the term containing x⁵" questions reduce to solving for r in the exponent - practice that algebra.

## Combinations with repetition
The number of ways to select r objects from n types, repetition allowed, is C(n+r-1, r).
- Equivalently the number of non-negative integer solutions of x₁+...+x_n = r.
- Example: 3 scoops from 5 flavours = C(7,3) = 35.
- Positive solutions of the same equation: C(r-1, n-1) after substituting y_i = x_i - 1.
**Exam tip:** Recognise the "stars and bars" pattern - distributing identical objects into distinct boxes.

## The Pigeonhole Principle
If n items enter k boxes with n > k, some box contains at least ⌈n/k⌉ items.
- Example: among 13 people, two share a birth month; among n+1 integers from 1..2n, one divides another (classic proof).
- Generalized: at least one box gets ⌈n/k⌉.
**Exam tip:** Say clearly what the pigeons and holes are - the modelling is the marks.

## Principle of Inclusion-Exclusion
Counts elements with at least one property by alternating sums:
- |A∪B| = |A|+|B|-|A∩B|.
- |A∪B∪C| = Σ|A| - Σ|A∩B| + |A∩B∩C|.
- Application: number of integers ≤1000 divisible by 2, 3 or 5 = 500+333+200-166-100-66+33 = 734.
**Exam tip:** For "not divisible by any", compute total minus the union - usually the cleaner route.

## Derangements
A derangement is a permutation with no element in its original position.
- Formula: D_n = n! (1 - 1/1! + 1/2! - 1/3! + ... + (-1)^n/n!) ≈ n!/e.
- Recursive form: D_n = (n-1)(D_{n-1} + D_{n-2}), D₁ = 0, D₂ = 1.
- Example: D₄ = 9 arrangements of 4 letters in wrong envelopes.
**Exam tip:** The hat-check/"letters in wrong envelopes" phrasing signals a derangement - quote the formula and the approximation.

## Quick self-check
1. **How many 3-letter words with distinct letters from 5 letters?** P(5,3) = 60.
2. **Number of ways to distribute 4 identical balls into 3 distinct boxes?** C(6,2) = 15.
3. **What is D₃?** 2.
