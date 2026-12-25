# Soft Computing Techniques (MRT307) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module completes the fuzzy side of the course with inference systems and defuzzification, then introduces genetic algorithms as the evolutionary member of soft computing. It closes with a short application case, optical character recognition, that combines neural and fuzzy ideas.

## Mamdani fuzzy inference
The Mamdani model uses fuzzy sets in both the antecedent and the consequent. For each rule:

IF x is A1 AND y is B1 THEN z is C1

the firing strength is the minimum (or product) of the antecedent memberships; the clipped consequent sets are aggregated by maximum and then defuzzified.

**Past KTU question:** Explain about Mamdani fuzzy inference model? Define defuzzification?

Key points:
- Rule output is a fuzzy set, so the result stays interpretable.
- Aggregation is usually max; implication is usually min.
- It needs a defuzzification step to produce a crisp control value.

## Sugeno and Tsukamoto models
- **Sugeno (Takagi-Sugeno):** the consequent is a crisp function, e.g., z = p*x + q*y + r, so the output is a weighted average of rule outputs. It trains well with least squares and is the basis of ANFIS.
- **Tsukamoto:** each consequent is a monotonic fuzzy set, and the crisp output of a rule is obtained by inverting its membership function; the final output is a weighted average.

**Past KTU question:** Elaborate about Sugeno and Tsukamoto fuzzy model with suitable example.

**Exam tip:** compare the three models in a table: consequent type, defuzzification need, training friendliness.

## Defuzzification methods
Defuzzification converts an aggregate fuzzy set into one crisp number.

- **Centroid (centre of area):** z* = integral z*mu(z) dz / integral mu(z) dz.
- **Bisector:** the value dividing the area into two equal halves.
- **Mean of maximum (MOM):** average of the values with maximum membership.
- **Smallest / largest of maximum:** the extremes of the maximum-membership plateau.
- **Weighted average:** used for Sugeno outputs.

**Past KTU question:** List out the different defuzzification methods?

Key points:
- Centroid is the most common but computationally heavier.
- MOM is cheap but ignores the shape of the aggregate.
- The choice affects smoothness of control surface.

## Genetic algorithms
A genetic algorithm (GA) searches by simulating evolution on a population of candidate solutions.

Main schemes:
- **Encoding:** binary, integer or real-valued chromosomes.
- **Fitness evaluation:** a scalar measure of solution quality.
- **Selection:** roulette wheel, tournament or rank selection, biasing reproduction toward fitter individuals.
- **Crossover:** recombination of parent chromosomes (single-point, two-point, uniform).
- **Mutation:** random perturbation to preserve diversity.

**Past KTU question:** Explain the different schemes (fitness evaluation, selection) used in genetic algorithms.

Mutation techniques include bit-flip mutation for binary strings, Gaussian mutation for real values, swap and inversion mutation for permutations, and adaptive mutation that shrinks as the population converges.

**Past KTU question:** Explain the mutation techniques used in genetic algorithm?

**Exam tip:** the schema theorem explains why short, low-order, above-average schemata grow in the population.

## Application: printer character recognition
A classic soft-computing application combines preprocessing (segmentation, normalization), feature extraction, a neural classifier (e.g., MLP or RBFN) and, optionally, fuzzy rules to resolve ambiguous characters. GA can tune the network weights or select features.

**Past KTU question:** Illustrate and explain the implementation of printer character recognition application.

**Exam tip:** describe the pipeline stages rather than claiming one specific algorithm is standard.

## Quick self-check
1. Which inference model uses crisp rule consequents? Answer: Sugeno.
2. What does centroid defuzzification compute? Answer: the centre of area of the aggregate fuzzy set.
3. Name three GA operators. Answer: selection, crossover and mutation.
