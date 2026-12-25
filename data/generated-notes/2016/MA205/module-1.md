# Probability (MA205) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Probability is the mathematics of uncertainty and the foundation of statistics, reliability and random processes. This module establishes the axioms, the rules for combining events, and the two central tools for reversing conditional information: total probability and Bayes' theorem.

## Sample space and events
An experiment has a sample space S of all possible outcomes; an event is a subset of S.

- Classical probability: P(A) = number of favourable outcomes / total equally likely outcomes.
- Relative-frequency interpretation: P(A) approaches the long-run proportion of occurrences.
- Axioms (Kolmogorov): P(A) ≥ 0; P(S) = 1; for mutually exclusive events, P(A ∪ B) = P(A) + P(B).

## Addition rule
For any two events, P(A ∪ B) = P(A) + P(B) − P(A ∩ B).

- If A and B are mutually exclusive, the intersection term vanishes.
- Complement: P(A′) = 1 − P(A).
- De Morgan's laws link unions and intersections of complements.

Example: rolling a die, A = even {2,4,6}, B = multiple of 3 {3,6}: P(A∪B) = 3/6 + 2/6 − 1/6 = 4/6.

**Exam tip:** Inclusion-exclusion for three events subtracts pairwise intersections and adds the triple intersection back.

## Conditional probability and independence
P(A|B) = P(A ∩ B) / P(B), provided P(B) > 0.

- Multiplication rule: P(A ∩ B) = P(A|B) P(B) = P(B|A) P(A).
- A and B are independent if P(A ∩ B) = P(A) P(B), equivalently P(A|B) = P(A).

**Exam tip:** Mutually exclusive events with non-zero probability are not independent - one precludes the other.

## Total probability and Bayes' theorem
If B₁, B₂, …, Bₙ partition the sample space:

P(A) = Σ P(A|Bᵢ) P(Bᵢ)

Bayes' theorem reverses the conditioning:

P(Bᵢ|A) = P(A|Bᵢ) P(Bᵢ) / Σ P(A|Bⱼ) P(Bⱼ)

Example: two urns - urn 1 (3 red, 1 white), urn 2 (1 red, 3 white), each chosen with probability ½. A red ball drawn has P(urn 1 | red) = (½·¾)/(½·¾ + ½·¼) = 0.75.

**Exam tip:** Identify the partition and the "effect" event carefully - most Bayes errors come from mixing P(A|B) with P(B|A).

## Quick self-check
1. State the addition rule. - P(A∪B) = P(A) + P(B) − P(A∩B).
2. When are two events independent? - When P(A∩B) = P(A)P(B).
3. What does Bayes' theorem compute? - The posterior probability of a cause given an observed effect.
