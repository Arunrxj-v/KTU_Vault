# Soft Computing (CST444) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module develops fuzzy logic from fuzzy sets to inference. It covers membership functions and set operations, linguistic variables and fuzzy rules, fuzzification and defuzzification methods, and the Mamdani and Sugeno inference mechanisms.

## Introduction to fuzzy logic
Fuzzy logic generalises classical two-valued logic to continuous truth values in [0,1], so propositions can be partially true. It was introduced by Zadeh (1965) to model vague concepts such as "hot", "fast" or "tall", and is the basis of fuzzy control.

## Fuzzy sets and their properties
A fuzzy set A on universe X is defined by μ_A: X → [0,1]. The support is {x | μ_A(x) > 0}, the core {x | μ_A(x) = 1}, the boundary 0 < μ < 1, the height the maximum membership, and a normal set has height 1. Convexity means membership does not dip between two points; the α-cut A_α = {x | μ_A(x) ≥ α} converts a fuzzy set into crisp sets.

## Fuzzy membership functions
Membership functions map an element to its degree of belonging: triangular, trapezoidal, Gaussian, bell, sigmoid and singleton are common. Their features are support, core, boundary, crossover points and shape. The choice reflects the semantics of the variable and affects the smoothness of the controller.

## Operations on fuzzy sets
Union: μ_{A∪B}(x) = max(μ_A, μ_B); intersection: min(μ_A, μ_B); complement: 1 − μ_A. Algebraic variants use products and sums. They obey commutativity, associativity, distributivity and De Morgan's laws, mirroring classical set theory.

## Linguistic variables and linguistic hedges
A linguistic variable takes linguistic values, e.g. temperature = {cold, warm, hot}, each modelled by a fuzzy set. Hedges modify them: "very A" often means μ_A² (concentration), "somewhat A" means √μ_A (dilation), and "more or less" dilates as well.

## Fuzzy relations
A fuzzy relation R on X × Y is a fuzzy set with membership μ_R(x, y) ∈ [0,1], describing graded associations such as "x is similar to y". Relations compose by max–min: μ_{R∘S}(x, z) = max_y min(μ_R(x,y), μ_S(y,z)).

## Fuzzy if–then rules
Rules have the form IF (antecedent) THEN (consequent), e.g. IF temperature is hot AND humidity is high THEN fan is fast. The antecedent combines clauses with fuzzy AND (min) or OR (max); the consequent assigns an output fuzzy set. A rule base is the heart of a fuzzy inference system.

## Fuzzification
Fuzzification converts crisp inputs into membership degrees in the input fuzzy sets, usually with singleton fuzzification (the input belongs fully to its measured value). For a crisp x it evaluates μ_A(x) for every antecedent set.

## Defuzzification and lambda cuts
Defuzzification converts the aggregated fuzzy output into a single crisp value. A λ-cut restricts a fuzzy set to elements with membership ≥ λ. Common methods: max-membership (height method), centroid of gravity z* = ∫zμ(z)dz / ∫μ(z)dz, weighted average, mean-max and centre of sums. **Exam tip:** centroid is the most-used and most-asked method; practise it on a small aggregated shape.

## Fuzzy inference mechanism: Mamdani and Sugeno
Mamdani inference fuzzifies inputs, evaluates each rule with min implication, aggregates consequents with max, and defuzzifies by centroid. Sugeno (Takagi–Sugeno) uses a crisp function in the consequent, e.g. z = ax + by + c, and combines outputs as a firing-weighted average. Sugeno is computationally lighter and easier to optimise; Mamdani is more interpretable linguistically.

## Quick self-check
1. What is an α-cut? The crisp set of elements whose membership is at least α.
2. How does a hedge like "very" usually modify a membership function? By squaring it (concentration).
3. State one advantage of Sugeno over Mamdani inference. Its output is a weighted average of crisp functions, which is efficient and well suited to optimisation.
