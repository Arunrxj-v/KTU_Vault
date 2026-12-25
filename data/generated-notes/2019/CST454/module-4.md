# Fuzzy Set Theory And Applications (CST454) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
A fuzzy inference system maps inputs to outputs through fuzzification, rule evaluation, aggregation, and defuzzification. This module covers defuzzification methods and the main inference models.

## Defuzzification
Defuzzification converts a fuzzy output into a crisp number.

- **Centroid:** z* = ∫ z μ(z) dz / ∫ μ(z) dz (centre of area).
- **First of maxima (FOM):** the smallest z with maximum membership.
- **Last of maxima (LOM):** the largest z with maximum membership.
- **Mean of maxima (MOM):** the average of all z with maximum membership.
- **Weighted average:** for Sugeno outputs, z* = Σ wᵢ zᵢ / Σ wᵢ.

**Past KTU question:** Illustrate the first of maxima and last of maxima methods in defuzzification.

**Exam tip:** Sketch the aggregated output curve, mark the maximum plateau, and show FOM at its left end and LOM at its right end.

## Fuzzy inference systems
A fuzzy inference system fuzzifies inputs, evaluates if-then rules, aggregates the results, and defuzzifies.

- **Mamdani model:** the consequent is a fuzzy set; intuitive and interpretable; common in control.
- **Sugeno (Takagi-Sugeno):** the consequent is a function (often linear) of the inputs; efficient and suited to optimisation and learning.
- **Tsukamoto model:** consequent membership functions are monotonic; each rule fires with a truth value, outputs are inverse membership values, and results are combined by weighted average.

**Past KTU questions:** Describe the Tsukamoto model for a fuzzy inference system. Considering a preference for higher interpretability over superior accuracy, which system, Mamdani or Sugeno, would be more suitable? Justify.

Justification sketch: Mamdani is usually preferred for interpretability because its consequents are fuzzy sets that read like natural-language rules; Sugeno is more accurate and efficient but its functional consequents are harder to interpret.

## Rule base design
- Cover the input space with enough rules.
- Avoid contradictory or overlapping rules with conflicting consequents.
- Tune membership functions and weights with data.

## Fuzzification and rule evaluation
- **Fuzzification** maps a crisp input to membership degrees in linguistic sets.
- A rule "IF x is A AND y is B THEN z is C" fires with strength min(μA(x), μB(y)) (or the product).
- **Aggregation** combines the clipped output sets, usually by max.
- **Defuzzification** then produces the crisp output.

## Quick self-check
1. Which defuzzification method computes the centre of area? - Centroid.
2. What distinguishes Sugeno from Mamdani? - Sugeno's consequent is a function; Mamdani's is a fuzzy set.
3. When is Tsukamoto appropriate? - When output membership functions are monotonic.
