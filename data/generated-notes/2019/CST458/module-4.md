# Software Testing (CST458) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Functional testing derives test cases from specifications rather than code structure. Input space modelling partitions the input domain into equivalence classes and selects combinations. This module covers ECP, its coverage criteria, boundary values, decision tables, and parameterised testing.

## Functional testing
Functional (black-box) testing treats the system as a black box and derives tests from requirements.

Steps:
1. Identify inputs, outputs, and functions.
2. Model the input space (equivalence classes, boundaries).
3. Select test values and combinations.
4. Build and run test cases.
5. Compare actual with expected output.

**Past KTU question:** What is functional testing? Highlight the important steps in functional testing.

## Equivalence class partitioning
Partition each input's domain into classes whose values are expected to behave the same.

Guidelines:
- Valid classes for normal input; invalid classes for erroneous input.
- For a range a ≤ x ≤ b, use one valid class and two invalid classes (x < a, x > b).
- For a boolean condition, use true and false classes.
- For a set of allowed values, use one class for the set and one invalid class per disallowed kind.
- Partition continuous values by behaviour, not arbitrarily.

**Past KTU question:** Give the guidelines for equivalence class partitioning.

## Coverage criteria for ECP
- **ACoC (All Combinations):** all combinations of classes across inputs; can explode exponentially.
- **ECC (Each Choice):** each class of each input appears at least once.
- **Pair-wise (PWC):** every pair of classes from any two inputs appears at least once.
- **Base Choice (BCC):** choose a base value for each input and vary one at a time.

**Past KTU question:** Discuss the following coverage criteria in equivalence class partitioning: ACoC, ECC, Pair-wise Coverage, Base Choice Coverage.

**Exam tip:** For two inputs with 3 and 2 classes: ACoC = 6 tests, ECC = max(3,2) = 3, BCC = 1 + (3-1) + (2-1) = 4, and PWC covers every pair.

## Boundary value analysis
BVA tests values on and around boundaries because defects cluster there.

For a range [a,b], test a-1, a, a+1, b-1, b, b+1.

Difference from ECP: ECP selects representatives of classes; BVA probes the edges where off-by-one errors live.

**Past KTU question:** Differentiate between boundary value analysis and equivalence class partitioning.

## Decision tables
A decision table lists conditions and actions; each column is a rule (test case).

Triangle example: conditions "A < B+C", "B < A+C", "C < A+B", "A=B", "B=C", "A=C"; actions: not a triangle, scalene, isosceles, equilateral. Each feasible rule becomes a test case.

**Past KTU question:** For the triangle classification specification, develop a decision table to generate test cases.

## Parameterised unit testing and Pex
- **Parameterised unit testing:** one test method runs for many input tuples, e.g. JUnit `@ParameterizedTest` with `@ValueSource` or `@CsvSource`.
- **Pex:** a Microsoft tool that explores .NET code paths and generates parameterised unit tests with high coverage using symbolic analysis and constraint solving.

**Past KTU question:** What is parameterised unit testing? How is Pex useful in generating parameterised unit tests?

## Orthogonal array testing
An orthogonal array OA(N, k, s, t) selects N tests over k factors with s levels, balancing all t-way combinations.

Example: 3 factors with 2 levels - exhaustive testing needs 2³ = 8 runs; an L4 array needs only 4 while ensuring every pair of levels appears.

Benefit: a large reduction in test count with balanced pair coverage, good for interaction defects.

**Past KTU question:** Discuss orthogonal array testing and explain how it reduces the number of test cases with a suitable example.

## Quick self-check
1. For the range [1,10], which boundary values does BVA test? - 0, 1, 2, 9, 10, 11.
2. Which ECP criterion is strongest? - ACoC (all combinations).
3. What does pair-wise coverage guarantee? - Every pair of classes from two inputs is covered.
