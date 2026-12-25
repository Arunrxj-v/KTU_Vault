# Software Testing (CST458) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Symbolic execution reasons about programs with symbolic rather than concrete inputs, bridging testing and proving. Grey-box testing combines structural knowledge with black-box views, and frameworks such as JUnit organise executable tests.

## Symbolic execution
Symbolic execution runs a program with symbolic values, maintaining a path condition over inputs and a symbolic state.

- A path condition is the conjunction of branch constraints taken to reach a point.
- A solver (e.g. an SMT solver) finds concrete inputs satisfying each path condition - these become concrete test cases.
- Execution branches into a tree at each conditional.

It is "midway between program proving and program testing": testing checks particular inputs, proving shows all inputs correct, while symbolic execution explores families of inputs symbolically over a finite set of paths (and may be incomplete because of loops or solver limits).

**Past KTU question:** Symbolic execution is a midway of program proving and program testing. Justify.

## Worked symbolic execution
For
```java
int intExp(int a, int n) {
  if (n < 0) throw new ArithmeticException();
  int out = 1;
  while (n > 0) {
    out = out * a;
    n = n - 1;
  }
  return out;
}
```
Paths:
- Path 1: n < 0 → exception; e.g. a=2, n=-1.
- Path 2: n = 0 → loop skipped, out=1; e.g. a=2, n=0.
- Path 3: n = 1 → one iteration, out=a; e.g. a=2, n=1.
- Path 4: n = 2 → two iterations, out=a²; e.g. a=3, n=2.

The symbolic tree grows with each loop iteration, so a loop bound keeps it finite.

**Past KTU question:** For intExp(A,N), perform symbolic execution, draw the symbolic execution tree, and give any three concrete test cases.

## Grey-box testing
Grey-box testing combines black-box behaviour with some white-box knowledge (architecture, database schema, logs).

Need:
- Understand internal structure without full source access.
- Useful for web services, distributed systems, and security testing.

Steps:
1. Identify the architecture and components.
2. Derive inputs from interfaces and known internals.
3. Design tests targeting component interaction and data flow.
4. Execute while monitoring logs and metrics.
5. Analyse results and iterate.

**Past KTU question:** Write the need for grey box testing and list the steps in grey box methodology.

## JUnit framework
JUnit is a unit-testing framework for Java.

- Annotations: `@Test`, `@BeforeEach`, `@AfterEach`, `@BeforeAll`, `@AfterAll`, `@ParameterizedTest`.
- Assertions: `assertEquals`, `assertTrue`, `assertThrows`.
- A runner executes test methods; fixtures set up and tear down state.
- Supports parameterised tests, mocking (via libraries), and IDE/CI integration.

**Past KTU question:** Discuss the JUnit framework for Java programming language.

## Quick self-check
1. What is a path condition? - The conjunction of branch constraints leading to a program point.
2. What makes symbolic execution incomplete? - Loops and solver limits can make paths infinite or unsolvable.
3. Which JUnit annotation marks a test method? - @Test.
