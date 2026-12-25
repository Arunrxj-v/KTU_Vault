# Soft Computing Techniques (221EME043) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces fuzzy logic: sets with graded membership, fuzzy operators, membership functions and the fuzzy inference process used in control and decision making.

## Fuzzy sets and membership

A fuzzy set allows elements to belong partially, with a membership grade \(\mu_A(x) \in [0,1]\), unlike a crisp set where membership is 0 or 1.

Key points:
- A fuzzy set is written \(A = \{(x, \mu_A(x)) \mid x \in X\}\).
- Membership functions can be triangular, trapezoidal, Gaussian, sigmoidal, etc.
- Classical set operations are generalised: union uses max, intersection uses min, complement is \(1-\mu\).

Tiny example: "tall" for a person of height 170 cm might have \(\mu = 0.6\), not simply true or false.

**Exam tip:** \(\alpha\)-cuts (elements with membership ≥ α) are a standard exam item and convert fuzzy sets into crisp sets.

## Fuzzy set operations and properties

For two fuzzy sets \(A\) and \(B\):
\[
\mu_{A \cup B}(x) = \max(\mu_A(x), \mu_B(x)), \quad
\mu_{A \cap B}(x) = \min(\mu_A(x), \mu_B(x)), \quad
\mu_{\bar{A}}(x) = 1 - \mu_A(x)
\]

Key points:
- Fuzzy sets violate the law of excluded middle: \(A \cup \bar{A} \neq X\) generally.
- Other operators exist (algebraic product, bounded sum, etc.).
- Hedges ("very", "somewhat") modify membership, e.g. \(\mu_{very A} = \mu_A^2\).

## Fuzzy relations and inference

A fuzzy relation \(R\) on \(X \times Y\) has membership \(\mu_R(x,y)\). Inference uses composition: given input fuzzy set \(A'\) and relation \(R\), output \(B' = A' \circ R\), with max-min composition:
\[
\mu_{B'}(y) = \max_x \min(\mu_{A'}(x), \mu_R(x,y))
\]

A typical fuzzy inference system (Mamdani):
1. **Fuzzification** – convert crisp inputs into membership grades.
2. **Rule evaluation** – apply IF–THEN rules, e.g. *IF temperature is hot AND humidity is high THEN fan speed is fast*.
3. **Aggregation** – combine rule outputs.
4. **Defuzzification** – convert the fuzzy result to a crisp value (centroid, weighted average, maximum).

Tiny example: centroid defuzzification:
\[
z^* = \frac{\sum_i \mu(z_i)\, z_i}{\sum_i \mu(z_i)}
\]

**Exam tip:** Know the difference between Mamdani (fuzzy consequents) and Sugeno (crisp function consequents) inference.

## Applications

- Control systems: washing machines, AC controllers, anti-lock braking.
- Decision support and risk assessment.
- Pattern recognition and image processing.
- Consumer electronics and medical expert systems.

Key points:
- Fuzzy control is useful when a precise process model is unavailable.
- Rules come from expert knowledge and can be tuned with data.
- Interpretability is a major advantage over black-box models.

## Quick self-check
1. Define a fuzzy set. — A set whose elements have graded membership values between 0 and 1.
2. What is defuzzification? — Converting the aggregated fuzzy output into a single crisp value.
3. Give the max–min composition formula. — \(\mu_{B'}(y) = \max_x \min(\mu_{A'}(x), \mu_R(x,y))\).
