# Probability (MAT208) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module builds probability from set theory: random experiments, sample spaces and events, the axioms, and the rules for combining probabilities. It ends with conditional probability, independence and Bayes' theorem, which underpin everything later.

## Random experiments, sample space and events

- A random experiment has observable outcomes that cannot be predicted with certainty.
- The **sample space** S is the set of all outcomes; an **event** is a subset of S.
- Set operations map to event language: union (A or B), intersection (A and B), complement (not A), difference, mutually exclusive sets (A ∩ B = ∅).
- De Morgan's laws: (A ∪ B)' = A' ∩ B', (A ∩ B)' = A' ∪ B'.
- Exhaustive events cover S; a partition is a collection of disjoint exhaustive events.

**Exam tip:** For problems with coins, dice or cards, list the sample space explicitly and count outcomes - many marks come from correct enumeration.

## Axioms and basic rules

Kolmogorov's axioms:
1. P(A) ≥ 0.
2. P(S) = 1.
3. For mutually exclusive A_1, A_2, ...: P(∪A_i) = ΣP(A_i).

Consequences:
- P(∅) = 0, P(A') = 1 - P(A).
- Addition rule: P(A ∪ B) = P(A) + P(B) - P(A ∩ B).
- If A ⊆ B then P(A) ≤ P(B).
- For finite sample spaces, P(A) = |A|/|S| (classical definition).

**Exam tip:** Use the addition rule with three events carefully - subtract pairwise intersections and add back the triple intersection.

## Conditional probability and independence

The probability of A given B is

P(A|B) = P(A ∩ B)/P(B),  P(B) > 0.

- Multiplication rule: P(A ∩ B) = P(A|B)P(B).
- Events A and B are independent if P(A ∩ B) = P(A)P(B), equivalently P(A|B) = P(A).
- Pairwise independence does not imply mutual independence for three or more events.

**Exam tip:** Do not assume independence unless the problem states it or it follows from the setup; check the product condition.

## Total probability and Bayes' theorem

If B_1, ..., B_n partition S, then for any A:

P(A) = Σ P(A|B_i)P(B_i)   (total probability)

P(B_k|A) = P(A|B_k)P(B_k) / Σ P(A|B_i)P(B_i)   (Bayes)

Key points:
- Bayes updates a prior P(B_k) into a posterior P(B_k|A) after observing A.
- Classic uses: medical testing with false positives, machine defect diagnosis, spam filtering.

**Exam tip:** Draw the event tree before substituting numbers; it prevents the most common denominator mistake.

## Quick self-check

1. State the addition rule for two events. - P(A∪B) = P(A)+P(B)-P(A∩B).
2. When are A and B independent? - When P(A∩B) = P(A)P(B).
3. What does Bayes' theorem compute? - The posterior probability of a hypothesis given evidence, from priors and likelihoods.
