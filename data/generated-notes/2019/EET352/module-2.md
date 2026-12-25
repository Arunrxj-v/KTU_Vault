# OBJECT ORIENTED PROGRAMMING (EET352) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the core of the Java language: data types, operators, control statements, classes and objects, inheritance and console I/O. It moves from the basic building blocks of a program to the object-oriented constructs that give Java its structure. Every later module builds on these fundamentals.

## Primitive Data Types
- Integer types: byte (8-bit), short (16-bit), int (32-bit) and long (64-bit).
- Floating-point types: float (32-bit) and double (64-bit).
- char (16-bit Unicode) and boolean (true/false).
- Java's primitive types have fixed sizes, which aids portability.

## Type Conversion and Casting
- Widening conversion is automatic (e.g. int to long or float).
- Narrowing conversion requires an explicit cast (e.g. (int) 3.7), with possible loss of information.
- Object references convert only within an inheritance hierarchy (upcasting is implicit, downcasting needs a cast).
- Integer division truncates; promotion rules decide the type of an expression.

## Variables, Arrays and Strings
- Variables: local, instance (object) and static (class) variables.
- Arrays are objects: int[] a = new int[10]; indexing runs from 0 to length−1, and bounds are checked at run time.
- Strings are immutable objects of class String; common methods are length(), charAt(), substring(), equals() and concat().
- StringBuffer/StringBuilder provide mutable string handling.

## Operators
- Arithmetic: + − * / %, with precedence and associativity rules.
- Bitwise: & | ^ ~ and shifts << >> >>>.
- Relational: == != < > <= >=; boolean logical: && || !.
- Assignment (=, +=, ...), the conditional (ternary) operator ?:, and operator precedence determine evaluation order.

**Exam tip:** Remember that == compares references for objects while equals() compares contents.

## Control Statements
- Selection: if, if–else, switch (with byte, short, int, char, String or enum).
- Iteration: while, do–while, for (including the enhanced for for arrays).
- Jump: break, continue and return, including labelled break/continue.
- Every switch case needs a break to avoid fall-through unless it is intentional.

## Object-Oriented Programming in Java: Classes and Objects
- Class fundamentals: fields, methods, constructors and initialisers.
- Declaring objects: ClassName ref = new ClassName(...); the reference variable refers to the heap object.
- Methods define behaviour; parameters are passed by value (a reference is itself passed by value).
- Constructors initialise objects and have the same name as the class.
- The this keyword refers to the current object; method overloading allows the same name with different parameter lists.

## Inheritance
- A subclass extends a superclass and inherits its accessible members (Java allows single class inheritance).
- Method overriding replaces an inherited method with the same signature; the super keyword calls the parent version or constructor.
- Constructors execute top-down: the superclass constructor runs before the subclass constructor.
- The Object class is the ultimate superclass of every class.
- Polymorphism is implemented through dynamic method dispatch on overridden methods.

**Exam tip:** Distinguish overloading (compile-time, same class) from overriding (run-time, subclass).

## Input/Output Basics
- Streams: System.in (InputStream), System.out and System.err (PrintStream).
- Reading console input with Scanner: import java.util.Scanner; Scanner sc = new Scanner(System.in); int n = sc.nextInt();
- Writing output: System.out.println(), print() and printf() for formatted output.
- Handle input validation and exceptions such as InputMismatchException.

## Quick self-check
1. What is the difference between == and equals() for strings? → == compares references, equals() compares contents.
2. What is method overloading? → The same method name with different parameter lists.
3. How is an object created? → With the new operator, e.g. Student s = new Student();.
