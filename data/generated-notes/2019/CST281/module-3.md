# OBJECT ORIENTED PROGRAMMING (CST281) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers modularity and robustness in Java: packages and class path, interfaces versus abstract classes, exception handling with checked and unchecked exceptions, and two introductory design patterns, Singleton and Adapter.

## Packages: Defining and Importing
A package groups related classes and provides a namespace. Declare it at the top of a file: `package com.example.util;`, matching the directory structure. Import members with `import com.example.util.Helper;` or `import com.example.util.*;`. Packages prevent name clashes, control visibility, and support modular deployment.

## CLASSPATH and Access Protection
CLASSPATH tells the compiler and JVM where to find compiled classes and packages (directories or JAR files). Access protection interacts with packages: `private` is class-only, package-private (no modifier) is visible inside the package, `protected` also reaches subclasses, and `public` is visible everywhere. A well-designed package exposes a small public API and hides implementation details.

## Interfaces versus Abstract Classes
An abstract class can hold state, constructors and any kind of methods, and a class extends only one. An interface declares a contract, supports multiple inheritance, and its fields are implicitly public static final; modern Java adds default and static methods. Use an abstract class for shared implementation in a closely related family, and an interface for a capability that unrelated types may implement.

## Defining, Implementing and Extending Interfaces
`interface Shape { double area(); }` declares the contract. `class Circle implements Shape { public double area() { return Math.PI*r*r; } }` must provide public implementations of all abstract methods. Interfaces extend other interfaces (`interface Polygon extends Shape`), and an object can be accessed through an interface reference: `Shape s = new Circle();` - enabling polymorphism.

## Checked and Unchecked Exceptions
Checked exceptions (IOException, SQLException) must be caught or declared; the compiler enforces it. Unchecked exceptions (RuntimeException and subclasses: NullPointerException, ArithmeticException, ArrayIndexOutOfBoundsException) signal programming errors and need not be declared. Errors (OutOfMemoryError) are serious conditions usually not handled. The distinction guides whether callers can reasonably recover.

## try, catch, Multiple Catch and Nested try
`try { ... } catch (ExceptionType e) { ... }` guards code that may fail. Multiple catch blocks handle different types, ordered from most specific to most general. A nested try allows a focused handler inside an outer one; an inner failure that is not handled propagates outward. Java 7+ multi-catch (`catch (IOException | SQLException e)`) reduces duplication.

## throw, throws, finally, Built-in and Custom Exceptions
`throw new IllegalArgumentException("msg");` raises an exception. `throws` in a method signature declares what may propagate. The `finally` block always executes (releases resources, closes files/connections), even on return or after an exception; try-with-resources is the modern alternative. Built-in exceptions come from the library; custom exceptions extend Exception (checked) or RuntimeException (unchecked) and add domain meaning.

## Singleton Pattern
Singleton ensures exactly one instance of a class and a global access point. A common thread-safe form is an eagerly initialised `private static final Singleton INSTANCE` with a private constructor and `public static Singleton getInstance()`. Lazy variants need synchronisation or an enum holder. Uses include configuration and shared resources; a critique is that it introduces global state and hinders testing.

## Adapter Pattern
Adapter converts the interface of a class into another interface expected by clients, letting incompatible types work together. In Java, `class MyAdapter implements Target { private Legacy legacy; public void request() { legacy.specificRequest(); } }` wraps the adaptee (object adapter), or a class adapter extends the adaptee. Examples include InputStreamReader bridging byte streams to character streams.

## Quick self-check
1. Can an interface have fields? Yes - implicitly public static final constants.
2. Which exceptions must be caught or declared? Checked exceptions (subclasses of Exception but not RuntimeException).
3. When does a finally block not execute? If the JVM exits (System.exit) or the thread dies catastrophically - otherwise it always runs.

