# Principles Of Object Oriented Techniques (ITT202) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module covers the supporting features that make OO programs robust and reusable - exception handling, templates/generics, standard collections and file I/O - and ends with a small case study showing how the principles fit together.

## Exception handling

Exceptions separate error detection from error handling.

- Keywords (C++/Java): `try`, `catch`, `throw`, `finally` (Java).
- A `try` block holds risky code; `catch` clauses match exception types; `throw` raises one.
- The exception propagates up the call stack until a matching handler is found; uncaught exceptions terminate the program.
- Custom exception classes inherit from a standard base (`std::exception` / `Exception`).
- Best practice: catch by reference, do not swallow errors, release resources with RAII (C++) or try-with-resources (Java).
- `finally` / destructors run during stack unwinding.

**Exam tip:** Write a short try-catch program for division by zero or file-not-found, and explain stack unwinding.

## Templates and generics

Templates (C++) and generics (Java/C#) let algorithms and containers work with many types without code duplication.

- **Function template:** `template <class T> T max(T a, T b) { return a > b ? a : b; }`
- **Class template:** e.g. `template <class T> class Stack { ... };`
- Instantiation happens at compile time in C++ (code is generated per type), while Java uses type erasure.
- Concepts/constraints (C++20) or bounded generics (`<T extends Comparable<T>>`) restrict acceptable types.
- Templates support generic programming and are the basis of the STL.

**Exam tip:** Contrast function overloading with templating - templates avoid repetition across types.

## Standard collections

The C++ STL and the Java Collections Framework provide tested data structures.

- **Sequence containers:** `vector`/`ArrayList` (dynamic array), `list`/`LinkedList`, `deque`.
- **Associative:** `map`/`TreeMap`, `set`, `unordered_map`/`HashMap`.
- **Adapters:** `stack`, `queue`, `priority_queue`.
- **Iterators** decouple algorithms from containers; algorithms such as `sort`, `find`, `accumulate` work through them.
- Complexity matters: `vector` indexing O(1), `map` lookup O(log n), `unordered_map` average O(1).

**Exam tip:** Match a container to a problem (frequent insertions -> list; fast lookup -> hash map) and justify with complexity.

## File I/O and persistence

- Streams: `ifstream`/`ofstream` (C++), `FileReader`/`BufferedReader` (Java).
- Modes: text vs binary; open with truncation, append or read.
- Always check open success and close resources (RAII or try-with-resources).
- Serialization saves object state; formats include CSV, JSON, XML and binary.

**Exam tip:** A typical question asks for a program that reads records from a file into objects and writes a filtered result.

## Mini case study: library management

Classes: `Book`, `Member`, `Loan`, `Library`. `Library` composes `Book` and `Member` collections; `Loan` associates a book with a member and dates. A `SearchStrategy` interface allows searching by title or author (Strategy pattern), `Observer` notifies members when a reserved book returns, and exceptions handle unavailable books. This illustrates encapsulation, composition, polymorphism and design patterns in one design.

**Exam tip:** In a case-study answer, list classes first, then relationships, then mention at least one principle or pattern applied.

## Quick self-check

1. What is stack unwinding? - Destruction of local objects while an exception propagates to its handler.
2. Why use templates? - Type-safe reuse of code without duplication.
3. Which STL container gives average O(1) lookup by key? - `unordered_map`.
