# Fuzzy Set Theory And Applications (CST454) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Fuzzy set theory generalises classical sets so that membership becomes a matter of degree. This module defines fuzzy sets and their vocabulary - support, core, boundary, height - and shows how they describe uncertainty in language and perception.

## Classical sets vs fuzzy sets
- **Classical set:** x ∈ A or x ∉ A; the characteristic function maps to {0,1}.
- **Fuzzy set A** on universe X: a membership function μA: X → [0,1], giving each element a degree of membership.

Notation: A = {(x, μA(x)) | x ∈ X}; for discrete sets, A = μ₁/x₁ + μ₂/x₂ + ...

## Membership function terminology
- **Support:** {x | μA(x) > 0}.
- **Core:** {x | μA(x) = 1}.
- **Boundary:** {x | 0 < μA(x) < 1}.
- **Height:** maxₓ μA(x).
- **Normal:** height = 1; **subnormal** otherwise.
- **α-cut:** A_α = {x | μA(x) ≥ α}, a crisp set for each α.

**Past KTU question:** For a given fuzzy set A, find the core, height and boundary.

**Exam tip:** Draw the membership curve and label support, core, boundary, and height - one figure answers most definition questions.

## Membership value assignment
- Intuition and expert knowledge
- Inference from polls or surveys
- Rank ordering of preferences
- Neural or fuzzy clustering, inductive learning
- Genetic algorithms for tuning

**Past KTU question:** Compare rank ordering and inference approach for membership value assignments.

## Fuzzy vs probability
Both use the interval [0,1], but they mean different things: probability measures the chance of an event, while fuzziness measures the degree to which an object belongs to a vaguely defined class. A probability distribution sums to 1 over outcomes; fuzzy memberships need not sum to anything.

## Common membership function shapes
- **Triangular:** three parameters (a, b, c), peaking at b.
- **Trapezoidal:** four parameters, with a flat top between b and c.
- **Gaussian:** μ(x) = exp(-(x-c)²/(2σ²)); smooth and symmetric.
- **Sigmoid:** μ(x) = 1/(1 + e^(-a(x-c))); monotonic, useful for gradual transitions.

The shape encodes the meaning of a linguistic term such as "warm" or "tall"; parameters are set by experts or learned from data.

## Quick self-check
1. What is the core of a fuzzy set? - The elements with membership equal to 1.
2. What is a normal fuzzy set? - One whose height is 1.
3. What is an α-cut? - The crisp set of elements with membership at least α.
