# Fuzzy Set Theory And Applications (CST454) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the standard operations on fuzzy sets, the linguistic hedges that modify them, and the classical laws that no longer hold with graded membership.

## Basic operations
For fuzzy sets A and B on X:

- **Union:** μA∪B(x) = max(μA(x), μB(x))
- **Intersection:** μA∩B(x) = min(μA(x), μB(x))
- **Complement:** μA′(x) = 1 - μA(x)

Other t-norms and t-conorms (algebraic product, algebraic sum, bounded sum) generalise these operations.

## Laws of classical logic that fail
In fuzzy set theory:

- **Law of contradiction** (A ∩ A′ = ∅) fails: with μA(x) = 0.5, min(0.5,0.5) = 0.5 ≠ 0.
- **Law of excluded middle** (A ∪ A′ = X) fails: max(0.5,0.5) = 0.5 ≠ 1.

Classical proofs use the fact that x either is or is not in A; with graded membership both laws can fail.

**Past KTU question:** Prove the law of contradiction and the law of excluded middle in fuzzy set theory.

**Exam tip:** Give the counterexample with membership 0.5 first, then state that the laws hold only for crisp memberships 0 and 1.

## Linguistic hedges
Hedges modify the meaning of a fuzzy set through operators:

- **Very** (concentration): μ_very A(x) = μA(x)².
- **Slightly** (dilation): μ_slightly A(x) = μA(x)^(1/2).
- **Extremely:** μA(x)³.
- "More or less" is another dilation; "not" is complement.

For μB(x) = x on [0,1]: very B has membership x², slightly B has √x.

**Past KTU questions:** For a fuzzy set B with μB(x) = x on [0,1], apply the hedges "very" and "slightly". What are linguistic hedges and how do they modify fuzzy sets?

## Properties of fuzzy sets
Commutativity, associativity, distributivity, idempotency, De Morgan's laws, and involution hold for min/max/complement. But (as shown above) the excluded middle and contradiction laws do not.

## Algebraic operations
Min/max is not the only choice:
- **Algebraic product:** μA·B(x) = μA(x)·μB(x).
- **Algebraic sum:** μA+B(x) = μA(x) + μB(x) - μA(x)μB(x).
- **Bounded sum:** min(1, μA(x) + μB(x)).

These are t-norms and t-conorms; the choice changes how rules combine in an inference system.

## Quick self-check
1. How is the union of two fuzzy sets defined? - Pointwise maximum of their membership values.
2. What does the hedge "very" do? - Concentrates the set by squaring the memberships.
3. For which memberships do the classical laws hold? - Only for 0 and 1 (crisp sets).
