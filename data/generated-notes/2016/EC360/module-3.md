# Soft Computing (EC360) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module goes deeper into fuzzy systems: methods of assigning membership values, fuzzy relations and propositions, defuzzification, Mamdani and Sugeno inference systems, fuzzy logic control, and applications of neural networks in control.

## Membership value assignment methods
- **Intuition:** the expert simply assigns memberships from experience (fast, subjective).
- **Inference:** memberships are derived from known facts and rules, e.g. `μA∪B`, `μA∩B` using max/min.
- **Rank ordering:** ask experts to order the elements, then assign membership values that reflect the ranking (e.g. from pairwise comparisons).
- Other methods: fuzzy statistics, neural-network learning, and genetic tuning of parameters.
- **Exam tip:** list the three named methods with one line each - the syllabus names exactly these.

## Fuzzy relations
- A fuzzy relation between X and Y: `R = {((x, y), μR(x, y))}`, i.e. a fuzzy subset of `X × Y`.
- Operations: union, intersection, complement; **composition** `R ∘ S` with `max-min`: `μR∘S(x, z) = max_y min(μR(x, y), μS(y, z))`.
- Projection and cylindrical extension also apply.
- Relations model rules ("temperature is high → fan is fast") and are the core of fuzzy inference.

## Fuzzy propositions and implications
- A fuzzy proposition: "x is A" (e.g. "speed is fast") with truth value `μA(x)`.
- Connectives use the same operators: `¬P = 1 − μP`, `P ∧ Q = min`, `P ∨ Q = max`.
- Fuzzy implication `A → B` is a fuzzy relation; common definitions: **Mamdani** `min(μA(x), μB(y))`, **Larsen** `μA(x) · μB(y)`, and **Zadeh** `max(1 − μA(x), min(μA(x), μB(y)))`.
- **Exam tip:** write at least the Mamdani implication - it is used in Mamdani FIS.

## Defuzzification
- Converts the aggregated fuzzy output set into a single crisp value.
- **Lambda cuts (α-cuts):** `Aα = {x | μA(x) ≥ α}`; decompose and reconstruct a fuzzy set from its α-cuts.
- **Methods:** centroid (center of area) `z* = ∫ z μC(z) dz / ∫ μC(z) dz`, weighted average, max membership (mean of maxima), first-of-maxima, and center of sums.
- Centroid is the most common but computationally heavier; maxima methods are faster but less smooth.
- **Exam tip:** for a triangular output set, the centroid can be computed exactly with the composite-shapes formula.

## Fuzzy inference systems - Mamdani and Sugeno
- **Mamdani FIS:** fuzzification → rule evaluation with min/max → aggregation → defuzzification (centroid). Rule consequent is a fuzzy set ("fan is fast").
- **Sugeno (Takagi-Sugeno-Kang):** consequent is a function of the inputs, usually a constant or linear polynomial (`z = ax + by + c`); output is a weighted average - faster and mathematically simpler, good for control and optimization.
- Both use the same antecedent fuzzification; they differ in consequent and defuzzification.
- **Exam tip:** a comparison table (consequent type, computational cost, interpretability) is a frequent 6-mark question.

## Fuzzy logic control systems
- Components: fuzzification, rule base, inference engine, defuzzification.
- Design: choose input/output variables, define membership functions, write rules, select scaling factors.
- Classic example: temperature control of a fan - `IF temperature is high THEN speed is fast`.
- Advantages: handles non-linearity and uncertainty, works from linguistic rules; drawbacks: rule explosion, tuning effort.

## Neural networks in control systems
- ANN controllers learn the inverse dynamics or approximate a nonlinear controller.
- Applications: process control, robotics, motor drives; hybrid neuro-fuzzy control combines interpretability with learning.
- **Exam tip:** mention supervised identification + controller network as a typical control scheme.

## Quick self-check
1. What is max-min composition? - `μR∘S(x, z) = max_y min(μR(x, y), μS(y, z))`.
2. Give the centroid defuzzification formula. - `z* = ∫ z μC(z) dz / ∫ μC(z) dz`.
3. How does Sugeno differ from Mamdani in the consequent? - Sugeno uses a crisp function (constant/linear), Mamdani a fuzzy set.
