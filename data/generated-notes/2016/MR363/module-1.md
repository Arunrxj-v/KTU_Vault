# Object Oriented Programming (MR363) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces object-oriented concepts and the Java programming environment, then covers the language's primitive data types, literals, operators and control statements. It builds the foundation needed for classes and objects in later modules.

## Basic object-oriented concepts
Object-oriented programming organises software around objects - data plus the operations on it - rather than around procedures. Its core ideas are encapsulation (bundling data and methods, hiding implementation), abstraction (exposing only essentials), inheritance (reuse by extending existing types) and polymorphism (one interface, many implementations). A class is a blueprint; an object is an instance of it.

## Introduction to Java and the runtime environment
Java source (.java) is compiled by javac into bytecode (.class), which runs on the Java Virtual Machine (JVM). Bytecode is platform-independent, and the JVM provides the machine-specific implementation - "write once, run anywhere". The Java Runtime Environment (JRE) contains the JVM and libraries; the JDK adds the compiler and development tools. Development platforms include the JDK, IDEs such as IntelliJ or Eclipse, and build tools such as Maven or Gradle.

## Java buzzwords and program structure
Java is described as simple, object-oriented, distributed, interpreted, robust, secure, architecture-neutral, portable, multithreaded, dynamic and high-performance (with JIT compilation). A Java program is a collection of classes; execution begins at public static void main(String[] args), which is in one class. Structure: package declaration (optional), import statements, class declaration, fields, methods. Comments are // line comments, /* block comments */ and /** documentation comments */ used by javadoc.

## Primitive data types and literals
- byte (8-bit), short (16), int (32), long (64) - signed integers
- float (32), double (64) - floating point
- char (16-bit Unicode)
- boolean (true/false)

Literals: integer (decimal, hex 0x, binary 0b, octal, with L for long), floating point (with F or D suffix; default double), character ('A', '\n'), string ("text"), boolean, and null. Java has automatic widening conversions but requires casts for narrowing (e.g. (int) 3.7).

## Operators
- Arithmetic: + − * / % (integer division truncates)
- Bitwise: & | ^ ~ << >> >>> (unsigned right shift)
- Relational: == != < > <= >=
- Boolean logical: && || ! (short-circuit) and & | ^ (non-short-circuit)
- Assignment: = += -= *= etc.
- Conditional (ternary): expr ? a : b
- Others: instanceof, ++/--, new, cast, method-call .

Operator precedence matters: arithmetic first, then relational, then logical, then assignment.

## Control statements
Selection: if, if-else, switch (works with int, char, String, enum). Iteration: while, do-while (at least once), for, and the enhanced for (for-each). Jump: break (exits a loop or switch; labelled break exits an outer loop), continue (skips to the next iteration; labelled continue), and return (exits a method).

## Quick self-check
1. What is bytecode? - Platform-independent compiled output of javac executed by the JVM.
2. Which types are primitive in Java? - byte, short, int, long, float, double, char and boolean.
3. What is the difference between && and &? - && short-circuits, & evaluates both operands.
