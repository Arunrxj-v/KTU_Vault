# Programming Methodologies (CST282) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module introduces systematic problem solving and the basic building blocks of programming: algorithms, variables, data types, operators and simple input/output. These foundations apply to every language.

## Problem Solving with Algorithms

**Definition:** An algorithm is a finite, ordered and unambiguous sequence of steps that solves a problem.

- Problem-solving cycle: understand the problem, analyse it, design a solution, code it, test it, debug it and maintain it.
- Properties of a good algorithm: finiteness, definiteness, input, output and effectiveness.
- A dry run (hand-tracing with sample input) catches logic errors before any code is written.
- Desk checking against edge cases (empty input, negative numbers) improves correctness further.
- Flowchart symbols: oval for start/stop, parallelogram for input/output, rectangle for process, diamond for decision, arrows for flow.
- Pseudocode expresses logic in structured English before coding.

**Exam tip:** Write algorithms with numbered steps and an explicit termination condition; examiners check for finiteness.

## Variables, Data Types and Operators

- A variable is a named memory location holding a value; it is declared and initialized before use.
- Basic data types: integer, floating point, character, boolean and string.
- Operators: arithmetic (+, -, *, /, %), relational (<, >, ==, !=), logical (AND, OR, NOT) and assignment (=).
- Type conversion may be implicit (widening) or explicit (casting).

**Exam tip:** Remember operator precedence: parentheses, unary, multiplicative, additive, relational, NOT, AND, OR.

## Input, Output and Expressions

- Programs read from standard input and write to standard output; formatting controls how values appear.
- Expression evaluation follows precedence and associativity; integer division truncates in C-like languages (7/2 gives 3), and % gives the remainder (7%2 gives 1).
- Mixed-type expressions promote to the wider type (int + float gives float).
- Comments and meaningful variable names improve readability; indentation defines blocks in Python, while braces do so in C-like languages.

**Exam tip:** Watch for integer division and off-by-one errors - they are the classic trap in simple programs.

## Quick self-check

1. State three properties of an algorithm. (Finiteness, definiteness and effectiveness - also input and output.)
2. What is the result of 7/2 and 7%2 in C-like languages? (3 and 1.)
3. Which symbol represents a decision in a flowchart? (A diamond.)
