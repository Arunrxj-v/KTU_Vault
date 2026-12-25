# Algorithms And Data Structures (RAT401) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 1 introduces data structures and the analysis of algorithms. It covers the classification of structures, the operations performed on them, asymptotic notation, recursive algorithms and methods of solving recurrence relations.

## Classification of data structures

**Past KTU question:** Differentiate between linear data structures and non-linear data structures.

- Linear: elements form a sequence, each with at most one predecessor and one successor (array, linked list, stack, queue).
- Non-linear: elements may have several predecessors/successors or a hierarchy (tree, graph).

**Past KTU question:** Explain the classification of data structures into primitive, non-primitive, linear and non-linear types with examples.

Primitive structures are basic built-in types (integer, float, character, boolean). Non-primitive structures are built from them and split into linear (arrays, lists, stacks, queues) and non-linear (trees, graphs). A second split is homogeneous (same-type elements) versus heterogeneous (records).

**Past KTU question:** Explain built-in and user-defined datatypes with examples.

Built-in types are supplied by the language (int, char, float, double). User-defined types are created by the programmer (struct in C, class in C++/Java, enum, typedef) to model a domain entity.

**Past KTU question:** With suitable examples discuss various operations in data structures.

Insert, delete, traverse, search, sort, merge and update. Their cost depends on the structure: insertion at the end of an array is O(1) but in the middle O(n); a linked list inserts in O(1) once the position is known.

## Algorithm complexity

**Past KTU question:** Explain the concept of asymptotic notations and their role in analysing algorithm efficiency.

Asymptotic notation describes growth for large input size n:

- O(f): upper bound, T(n) ≤ c·f(n) for large n.
- Ω(f): lower bound.
- Θ(f): tight bound, both O and Ω.
- o(f) and ω(f): strict bounds.

They ignore constants and lower-order terms, so they compare algorithms independent of machine speed. Analyze best, worst and average cases; the average case needs a probability model for the input.

**Past KTU question:** Calculate the best case, worst case and average case complexity of an algorithm.

For linear search on n elements: best O(1) (first element), worst O(n), average O(n) assuming a uniform position. For quicksort: best/average O(n log n), worst O(n²).

## Recursion

**Past KTU question:** Explain the notion of recursive algorithms and any four types with examples.

A recursive algorithm calls itself on a smaller input, with a base case. Types:

- Tail recursion: the recursive call is the last operation (factorial accumulator).
- Linear recursion: one recursive call per step (factorial, Fibonacci naive).
- Binary recursion: two calls per step (Fibonacci, merge sort).
- Multiple/nested recursion: more than two calls or parameter changes inside the call (Ackermann, tree traversal).
- Mutual recursion: functions call each other (even/odd).

## Recurrence relations

**Past KTU question:** Mention various methods for solving recurrence relations and explain forward substitution.

Methods: substitution (forward/backward), recursion tree, master theorem, characteristic equation, and generating functions.

Forward substitution: expand T(n) = T(n−1) + c step by step:
T(n) = T(n−2) + 2c = … = T(1) + (n−1)c = O(n).
For T(n) = 2T(n/2) + cn, expansion gives cn log n + O(n) = O(n log n).

**Exam tip:** Write the recurrence, expand two or three steps, spot the pattern, and verify by induction.

## Quick self-check

1. Define Θ notation. Answer: T(n) is bounded above and below by f(n) up to constants.
2. Which structure is non-linear? Answer: a tree (or graph).
3. Solve T(n) = T(n−1) + n. Answer: O(n²).
