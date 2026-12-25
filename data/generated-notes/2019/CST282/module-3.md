# Programming Methodologies (CST282) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Data structures organize data so that operations are efficient, and modular design organizes code so that programs stay maintainable. This module covers arrays and strings, basic linear structures, searching and sorting, and the principles of modularity.

## Arrays and Strings

**Definition:** An array is a fixed-size, indexed collection of elements of the same type; a string is a sequence of characters.

- Indexing typically starts at 0; an array of size n has valid indices 0 to n-1.
- Common operations: traversal, insertion, deletion, searching and finding the maximum.
- Strings support length, concatenation, comparison, substring, and character access; many languages treat them as arrays of characters.
- Row-major storage maps a 2-D array to a 1-D address: address = base + (row × columns + column) × element size.

**Exam tip:** Mention bounds checking - accessing outside 0..n-1 is the classic runtime error.

## Lists, Stacks and Queues

- A list is an ordered collection that supports insertion and deletion at arbitrary positions.
- A stack is last-in-first-out (LIFO): `push` and `pop` at one end; used for function calls, undo, expression evaluation and bracket matching.
- A queue is first-in-first-out (FIFO): `enqueue` at the rear and `dequeue` at the front; used in scheduling and buffering.
- Implementations: array-based (fixed capacity) or linked (dynamic, pointer-based).

**Exam tip:** Contrast stack and queue in one table (order, operations, applications).

## Searching and Sorting

- Linear search scans each element: O(n) worst case, works on unsorted data.
- Binary search halves the interval: O(log n) but requires sorted data.
- Simple sorts (bubble, selection, insertion) are O(n²); divide-and-conquer sorts (merge, quick) average O(n log n).
- Comparison of sorts: stability, in-place behaviour, worst case and memory use.

**Exam tip:** Trace a sort on a small array step by step; examiners award marks for the intermediate passes.

## Modular Design

**Definition:** Decomposing a program into independent, cohesive modules with clear interfaces.

- Abstraction hides implementation behind an interface.
- High cohesion (one module, one responsibility) and low coupling (few dependencies between modules) are the goals.
- Modules appear as functions, classes, files or packages/libraries; reusable libraries (standard library, packages) speed development.

**Exam tip:** Define cohesion and coupling, and give one example of good and bad design.

## Quick self-check

1. What is the complexity of binary search? (O(log n), on sorted data.)
2. Which structure is LIFO? (A stack.)
3. Why is low coupling desirable? (Modules are easier to test, change and reuse.)

