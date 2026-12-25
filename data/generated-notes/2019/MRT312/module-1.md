# Object Oriented Programming (MRT312) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces object-oriented concepts and the Java programming environment. It covers the JVM and bytecode execution model, Java program structure, primitive data types and literals, operators, and control statements.

## Basic object-oriented concepts and Java environment
OOP organizes software around objects that combine data and behaviour.
- Four core principles: encapsulation, inheritance, polymorphism and abstraction.
- Java source is compiled to bytecode, which runs on the Java Virtual Machine (JVM); this gives "write once, run anywhere".
- The Java compiler (`javac`) produces `.class` files; the JVM interprets or JIT-compiles them.
- Development platforms include the JDK (compiler and tools), JRE (runtime) and JVM (execution engine).
**Exam tip:** Distinguish JDK ⊃ JRE ⊃ JVM; a common one-mark question.

## Java buzzwords and program structure
Java is characterized by a set of design goals.
- Buzzwords: simple, object-oriented, portable, platform-independent, secure, robust, multithreaded, interpreted, high-performance, distributed and dynamic.
- A program consists of packages, classes and methods; execution starts at `public static void main(String[] args)`.
- Comments: single-line `//`, multi-line `/* ... */`, documentation `/** ... */`.
- File name must match the public class name, with a `.java` extension.
**Exam tip:** Write a minimal working class with `main`; syntax errors there cost easy marks.

## Primitive data types and literals
Java has eight primitive types.
- Integers: `byte` (8-bit), `short` (16), `int` (32), `long` (64).
- Floating point: `float` (32), `double` (64); character: `char` (16-bit Unicode); boolean: `true`/`false`.
- Literals: decimal, hexadecimal (`0x`), binary (`0b`), octal (leading `0`), floating-point, character, string and boolean.
- Wrapper classes (`Integer`, `Double`, ...) box primitives as objects.
**Exam tip:** `int` is 32-bit and `char` is 16-bit Unicode; remember that a `String` is not a primitive.

## Operators
Operators combine and transform values.
- Arithmetic: `+ - * / %`; integer division truncates; `%` is the remainder.
- Bitwise: `& | ^ ~ << >> >>>` (the last is unsigned right shift).
- Relational: `== != < > <= >=`; logical: `&& || !`.
- Assignment: `=`, compound forms (`+=`, `-=`, ...); conditional (ternary): `cond ? a : b`.
- Precedence and associativity determine evaluation order; use parentheses for clarity.
**Exam tip:** `&&` and `||` short-circuit; `&` and `|` evaluate both operands.

## Control statements
Control flow is expressed through selection, iteration and jump statements.
- Selection: `if`, `if-else`, `switch` (works with integral types, `char`, `String` and enums).
- Iteration: `while`, `do-while`, `for`, enhanced `for` for arrays/collections.
- Jump: `break` (also labeled), `continue` (also labeled), `return`.
- A `switch` without `break` falls through to the next case; `default` handles unmatched values.
**Exam tip:** Remember the enhanced `for` cannot modify array elements through its loop variable.

## Quick self-check
1. What is the entry point of a Java program? Answer: `public static void main(String[] args)`.
2. Which primitive type stores Unicode characters? Answer: `char`.
3. What is the difference between `>>` and `>>>`? Answer: `>>` sign-extends; `>>>` fills with zeros.
