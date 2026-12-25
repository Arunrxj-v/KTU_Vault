# Introduction To Software Testing (CST382) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the two classical families of test design: white-box (structural) techniques that use the code, and black-box (functional) techniques that use the specification. It explains coverage criteria, control-flow and data-flow testing, mutation testing, and the main black-box methods with their strengths and limits.

## White-Box Testing
White-box testing derives test cases from the internal structure of the program. The main activities are static testing (reviews, static analysis, code inspection) and structural testing (execute paths). It needs source code and is usually applied at unit level.

### Control-Flow Coverage
Model the program as a control-flow graph (nodes = statements or blocks, edges = possible transfers). Then:
- **Statement coverage:** every statement executed at least once.
- **Branch/decision coverage:** every decision takes both true and false outcomes.
- **Condition coverage:** every atomic condition takes both values.
- **Path coverage:** every feasible path from entry to exit is executed (usually infeasible for loops).
Coverage `= items exercised / total items`. Branch coverage subsumes statement coverage; path coverage subsumes branch coverage.
**Exam tip:** Given a flow graph and a set of paths, compute statement and branch coverage percentages - a standard numerical question.

### Data-Flow Testing
Data-flow testing tracks the life cycle of variables: definition (d), use (u), and kill. For each variable, test definition-use (du) paths from a definition to a reachable use, and the all-uses criterion requires every du pair to be exercised. It targets the "define once, use wrongly elsewhere" class of bugs.

### Mutation Testing
Mutation testing evaluates the quality of a test suite: small syntactic changes (mutants) are injected, e.g. `a > b` becomes `a >= b`. A mutant is killed if some test fails on it. Mutation score `= killed mutants / total non-equivalent mutants`. Equivalent mutants behave identically and cannot be killed; they must be identified manually.

## Black-Box Testing
Black-box testing treats the system as an opaque box and derives tests from requirements, inputs and expected outputs.

### Equivalence Partitioning
Divide the input domain into classes that should be handled the same way (valid and invalid). One representative value per class is enough. Example: age field accepting 18-60 has classes `<18`, `18-60`, `>60`; test one value from each.

### Boundary Value Analysis
Defects cluster at boundaries. For the range 18-60 test 17, 18, 19, 59, 60, 61. Combine with equivalence partitioning for strong coverage. Variants are robust BVA (includes out-of-range values) and worst-case BVA (all combinations).

### Decision Table Testing
Enumerate conditions and the corresponding actions in a table; each column is a rule and each rule yields a test case. It is excellent for business rules with interacting conditions, and it exposes impossible or contradictory combinations.

### State Transition Testing
Model states, events, transitions and actions. Tests cover every state, every transition, and invalid transitions. Useful for protocols, embedded controllers, and menu-driven systems.

### Cause-Effect Graphing
Convert requirements into causes (inputs) and effects (outputs), draw a graph with boolean constraints (E, I, O, R), and convert it into a decision table. It systematically captures combinations that plain input partitioning misses.

### Error Guessing and Combinatorial Testing
Error guessing uses tester experience with typical faults (empty input, zero, wrong types, division by zero, race conditions). Combinatorial methods (pairwise, orthogonal arrays) cover interactions of parameters with far fewer cases than the full cartesian product.
**Exam tip:** For a given specification, be prepared to list equivalence classes, boundaries, and a decision table - these are the recurring exam questions.

## Quick self-check
1. *Does branch coverage imply statement coverage?* - Yes: exercising both outcomes of every branch necessarily executes every statement reachable from the entry.
2. *What is an equivalent mutant?* - A mutant that behaves exactly like the original program and therefore cannot be killed by any test.
3. *Which black-box technique is best for a numeric input range?* - Boundary value analysis, usually combined with equivalence partitioning.
