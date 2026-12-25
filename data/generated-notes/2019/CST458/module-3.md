# Software Testing (CST458) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Data flow testing focuses on where variables are defined and where those definitions are used (DU pairs). This module covers data flow analysis, call graphs, inheritance graphs, and coupling du-pairs.

## Definitions: def and use
- **Definition (def):** a statement that assigns a value to a variable.
- **Use:** a statement that reads the variable; a **predicate use (p-use)** is in a condition, a **computation use (c-use)** is in a computation.
- **DU pair:** a def and a use of the same variable where the use is reachable from the def without redefinition.
- **DU path:** a path from a def to a use with no intervening redefinition.

Coverage criteria include all-defs, all-uses (all DU pairs), and all-du-paths.

## Data flow analysis example
For
```java
public int gcd(int x, int y) {
  int tmp;
  while (y != 0) {
    tmp = x % y;
    x = y;
    y = tmp;
  }
  return x;
}
```
Defs and uses:
- x and y are used in `y != 0` (p-use) and redefined in the loop.
- `tmp = x % y` defines tmp, uses x and y.
- `x = y` defines x, uses y.
- `y = tmp` defines y, uses tmp.
- `return x` uses x.

Valid DU pairs include: tmp defined in the loop → used in `y = tmp`; x defined in `x = y` → used in `x % y` on the next iteration; y defined in `y = tmp` → used in `y != 0`; and x defined → used by `return x` when the loop exits (x may also come from before the loop).

**Past KTU question:** Using the gcd code snippet, perform data flow analysis and find all valid DU pairs.

## Call graph and inheritance graph
- **Call graph:** nodes are functions/methods; an edge caller → callee exists when one calls another. Used for integration testing and impact analysis.
- **Inheritance graph:** nodes are classes; edges represent inheritance. It guides testing of overridden methods and polymorphic calls.

**Past KTU question:** Explain call graph, inheritance graph, and coupling du-pairs with examples.

## Coupling du-pairs
Coupling between classes occurs when a method defines a variable that another method uses, directly or through fields. A coupling du-pair links a def in one method or class to a use in another. These support testing of interactions between classes in object-oriented systems.

## Quick self-check
1. What is a p-use? - A use of a variable in a predicate (condition).
2. What does all-uses coverage require? - Every DU pair is exercised at least once.
3. What does a call graph show? - Caller-callee relationships between functions.
