# Soft Computing Techniques (MRT307) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces fuzzy set theory: its terminology, membership functions, operations, the extension principle and fuzzy relations with their compositions. These ideas provide the mathematical vocabulary used by the fuzzy inference systems of the next module.

## Fuzzy set terminology
A fuzzy set A on a universe X is defined by a membership function mu_A: X -> [0,1]. Unlike a classical set, elements may belong partially.

Key terms:
- **Support:** the set of elements with membership > 0.
- **Core:** elements with membership = 1.
- **Boundary:** elements with 0 < membership < 1.
- **Alpha-cut:** the crisp set A(alpha) = {x : mu_A(x) >= alpha}.
- **Convex fuzzy set:** every alpha-cut is convex, i.e., membership has a single peak.
- **Cardinality / relative cardinality:** the sum of membership values (normalized by |X|).

**Past KTU question:** What are the different terminologies used in fuzzy set?

**Exam tip:** remember that an alpha-cut converts a fuzzy set into a crisp set, which is often how rules are evaluated in practice.

## Membership functions
Membership functions map a numeric variable to a grade of membership.

Trapezoidal function mu(x) = max(min((x-a)/(b-a), 1, (d-x)/(d-c)), 0) for parameters a <= b <= c <= d.

Sigmoidal function mu(x) = 1 / (1 + exp(-a*(x - c))).

**Past KTU question:** Trapezoidal Membership Function; Sigmoidal Membership function.

Key points:
- Triangular and trapezoidal shapes are piecewise linear and cheap to compute.
- Sigmoidal and Gaussian shapes are smooth and differentiable, which helps gradient-based learning.
- The choice of shape and parameters changes the interpretability of the model.

**Past KTU question:** Based on your own intuition find the membership value for Age of people.

Example: define "young" as 1 up to age 20, falling linearly to 0 at 40; "middle-aged" as a triangle peaking at 45; "old" as rising from 0 at 50 to 1 at 70. The exact numbers are a modelling choice - the point is that overlapping membership functions cover the universe smoothly.

## Set operations
Standard operations are generalized pointwise:
- Union: mu(A union B)(x) = max(mu_A(x), mu_B(x)).
- Intersection: mu(A intersect B)(x) = min(mu_A(x), mu_B(x)).
- Complement: mu(not A)(x) = 1 - mu_A(x).

Alternative t-norms and t-conorms (product, probabilistic sum) are used in practice.

**Past KTU question:** Explain the fuzzy set theory with its features and operations?

**Exam tip:** list max/min as the default pair, then mention product/sum as alternatives.

## Extension principle
The extension principle generalizes a crisp function f: X -> Y to fuzzy sets: if A is fuzzy on X, then B = f(A) has membership

mu_B(y) = sup { mu_A(x) : x in X, f(x) = y }

It lets arithmetic and algebraic operations be applied to fuzzy quantities.

**Past KTU question:** Illustrate the concept of extension principle with an example.

Example: for A = "about 2" = {1/0.5, 2/1.0, 3/0.5} and f(x) = x^2, the image is {1/0.5, 4/1.0, 9/0.5}.

## Fuzzy relations and composition
A fuzzy relation R on X x Y is a fuzzy set of pairs with membership mu_R(x, y). Composition combines two relations.

- **Max-min composition:** mu(R o S)(x, z) = max_y min(mu_R(x, y), mu_S(y, z)).
- **Max-product composition:** mu(R o S)(x, z) = max_y (mu_R(x, y) * mu_S(y, z)).

**Past KTU question:** Two fuzzy relations are given; obtain a) max-min composition and b) max-product composition.

Procedure: for every pair (x, z), compute min (or product) along each intermediate y, then take the maximum over y.

**Exam tip:** keep the matrices aligned; the inner dimension (shared set Y) must match.

## Quick self-check
1. What is an alpha-cut? Answer: the crisp set of elements whose membership is at least alpha.
2. Write the max-min composition formula. Answer: max over y of min(R(x,y), S(y,z)).
3. What does the extension principle do? Answer: it maps a fuzzy set through a crisp function using the supremum of memberships of pre-images.
