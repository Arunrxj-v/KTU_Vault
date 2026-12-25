# Object Oriented Programming (PBCST304) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces Java and the object-oriented paradigm. It covers the structure and runtime of a Java program, primitive and reference types, arrays, strings, operators and control statements, before moving to classes, objects, constructors and interfaces.

## Java program structure, environment and JVM
A Java program consists of class declarations; execution begins at public static void main(String[] args).
- Source (.java) is compiled by javac into bytecode (.class), then executed by the Java Virtual Machine (JVM).
- The JVM is platform-specific but bytecode is portable: "write once, run anywhere". The JDK bundles compiler and runtime.
**Exam tip:** Explain the JDK → JVM pipeline with a one-line diagram - a common short question.

## Primitive data types, wrapper types, casting and autoboxing
- Primitives: byte, short, int, long, float, double, char and boolean - they hold values, not objects.
- Wrapper classes (Integer, Double, Character...) box primitives as objects; autoboxing converts automatically, unboxing reverses it.
- Casting: widening (int → long) is implicit; narrowing (long → int) needs an explicit cast and may truncate.
**Exam tip:** Give one autoboxing example and warn about NullPointerException when unboxing null.

## Arrays, Strings and the Vector class
- Arrays: fixed-size, contiguous, zero-indexed, with a length field; int[] a = new int[5].
- Strings are immutable objects; concatenation creates new objects, and StringBuilder is preferred for heavy edits. Common methods: length(), substring(), equals(), indexOf().
- Vector is a synchronized, growable array; ArrayList is unsynchronized and generally faster.
**Exam tip:** Contrast String immutability and Vector synchronization with their alternatives - high-yield comparisons.

## Operators, precedence and control statements
- Operator groups: arithmetic, bitwise, relational, boolean logical, assignment and conditional (ternary ?:).
- Precedence: postfix, unary, multiplicative, additive, relational, equality, && then ||, assignment; parentheses override.
- Control statements: selection (if, switch), iteration (while, do-while, for, enhanced for) and jump (break, continue, return).
**Exam tip:** Trace a small snippet with ++i vs i++ - examiners love evaluating the subtle difference.

## Functions, command-line arguments and varargs
- Methods declare return type, name, parameter list and body; overloading is allowed, return type alone is not enough to overload.
- Command-line arguments arrive as a String[] in main.
- Variable-length arguments (int... values) accept zero or more values and must be last in the parameter list.
**Exam tip:** State the two varargs rules: last parameter and at most one.

## Classes, objects, methods, constructors, access modifiers, this
- A class is a blueprint; an object is an instance created with new. Object references point to the instance (multiple references can share one object).
- Constructors initialise objects, share the class name and have no return type; Java provides a default constructor if none is declared.
- Access modifiers: private (class only), default (package), protected (package + subclasses), public (everywhere).
- this refers to the current object - for field shadowing, constructor chaining this(...) and method return.
**Exam tip:** Distinguish constructor overloading from method overloading, and explain this(...) chaining.

## Abstract classes and interfaces
- Abstract class: cannot be instantiated, may mix abstract and concrete methods, single inheritance.
- Interface: a contract of (mostly) abstract methods and constants; a class implements many interfaces, and default/static methods are allowed in modern Java.
**Exam tip:** Compare abstract class vs interface on state, inheritance count and use-case - a standard 5-mark question.

## OOP concepts and paradigms
- Four pillars: abstraction (hide details), encapsulation (data + methods, private fields), inheritance (reuse via IS-A), polymorphism (one interface, many forms).
- Procedural programming organises around functions and steps; OOP organises around objects combining data and behaviour, improving reuse and maintainability.
- Microservices: small independently deployable services, each owning its data - an architectural scaling of encapsulation.
**Exam tip:** Give a real example for each pillar (e.g., encapsulation via private balance and getter/setter).

## Quick self-check
1. **What does the JVM execute?** Bytecode, produced by javac from Java source.
2. **Difference between == and equals() for Strings?** == compares references; equals() compares content.
3. **Why does this(...) appear in a constructor?** To chain to another constructor of the same class.
