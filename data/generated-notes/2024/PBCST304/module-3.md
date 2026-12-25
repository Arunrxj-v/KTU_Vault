# Object Oriented Programming (PBCST304) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers Java's modularity and error-handling mechanisms: packages for namespaces and access control, interfaces for contracts, exceptions for robust programs, and two classic design patterns - Singleton and Adapter.

## Packages: defining, CLASSPATH, access protection, importing
A package groups related classes into a namespace (e.g., java.util).
- Declare with package pkg.name; at the top of the file; directory structure must match the package name.
- CLASSPATH tells the compiler/JVM where to find compiled packages; IDE builds manage it automatically.
- Access protection: private (class), default/package-private, protected (subclasses), public - packages are the boundary for the default level.
- Import with import java.util.*; or fully qualified names.
**Exam tip:** Compare the four access levels in a table with "same class / same package / subclass / everywhere" columns.

## Interfaces: defining, implementing, extending
An interface declares a contract: abstract methods (implicitly public) and constants (public static final).
- interface Shape { double area(); } is implemented by class Circle implements Shape.
- A class can implement multiple interfaces - Java's answer to multiple inheritance of type.
- Interface references can point to implementing objects (polymorphism); interfaces can extend other interfaces.
- Versus abstract classes: interfaces have no instance state, support multiple implementation, and model capabilities; abstract classes share state and code with single inheritance.
**Exam tip:** The abstract class vs interface comparison appears almost every year - prepare a crisp table.

## Exception handling: checked and unchecked exceptions
An exception is an object representing an abnormal event; Throwable splits into Error (rarely handled) and Exception.
- Checked exceptions (IOException, SQLException) must be caught or declared; unchecked ones (RuntimeException, NullPointerException, ArithmeticException) are not enforced by the compiler.
- try encloses risky code; catch handles specific types; multiple catches must order specific before general; nested try handles local failures separately.
- throw raises an exception; throws declares it; finally always executes (cleanup), even with return.
- Custom exceptions extend Exception (checked) or RuntimeException (unchecked) and typically add constructors.
**Exam tip:** Write a small example with try-catch-finally and state the output order - graders test the finally-before-return rule.

## Design pattern: Singleton
Ensures exactly one instance of a class with a global access point.
- Implementation: private constructor, private static instance field, public static getInstance() method.
- Lazy creation with a null check; thread safety via synchronized or an enum-based singleton.
- Uses: configuration managers, connection pools, logging.
**Exam tip:** Write the lazy singleton code from memory - short and highly repeatable.

## Design pattern: Adapter
Converts the interface of a class into another interface clients expect - lets incompatible classes work together.
- Object adapter composes the adaptee; class adapter inherits from it (less flexible in Java).
- Example: a legacy Printer class exposing printOldText() wrapped in a PrinterAdapter implementing a modern print(String) interface.
- Uses: integrating legacy code, third-party libraries or incompatible APIs.
**Exam tip:** Draw the class diagram (Client → Target ← Adapter → Adaptee) and one code snippet; contrast with Decorator briefly if asked.

## Quick self-check
1. **Why must a package directory match its name?** Because the compiler and class loader resolve classes using the package path.
2. **Which exceptions must be declared or caught?** Checked exceptions, subclasses of Exception that are not RuntimeException.
3. **What guarantees a single Singleton instance?** A private constructor plus one static instance exposed by getInstance().
