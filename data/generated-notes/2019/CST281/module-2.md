# OBJECT ORIENTED PROGRAMMING (CST281) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers polymorphism and inheritance in Java: overloading, passing and returning objects, recursion, static and final members, inner classes, super/sub classes, the super keyword, protected members, constructor call order, overriding, dynamic dispatch and final.

## Method Overloading
Overloading defines several methods with the same name but different parameter lists (number, type or order) in the same class. The compiler chooses the version by signature at compile time (static binding). Return type alone cannot distinguish overloads.

## Objects as Parameters and Returning Objects
Java passes arguments by value. For primitives the value is copied; for object references, the reference is copied, so the method can modify the object's fields but cannot repoint the caller's variable. Methods can also return objects, which supports chained and factory-style APIs: `Point p = new Point().withX(3);`.

## Recursion
A recursive method calls itself with a smaller input and must have a base case to stop. Classic examples are factorial (n! = n·(n−1)!), Fibonacci, tree traversal and merge sort. Each call creates a stack frame; deep recursion risks StackOverflowError. Recursion is often more elegant than iteration but can be slower and memory-hungry without memoisation.

## Static Members and Final Variables
Static fields and methods belong to the class, not to an instance, and are accessed via the class name (e.g. `Math.max`). Static methods cannot use `this` or access instance members directly. A `final` variable cannot be reassigned after initialisation; for object references, final locks the reference, not the object's contents. Constants are `static final`.

## Inner Classes
An inner class is declared inside another class. A non-static inner class has an implicit reference to the outer instance; a static nested class does not. Local and anonymous inner classes are declared inside methods/expressions and are common for event listeners or small callbacks. Inner classes aid encapsulation and grouping of tightly coupled logic.

## Inheritance: Super Class, Sub Class and Types
Inheritance (`extends`) creates a subclass that inherits accessible members of a superclass, forming an is-a relationship. Java supports single class inheritance but multiple interface implementation. Types include single, multilevel, hierarchical and (through interfaces) multiple. Constructors are not inherited. Inheritance promotes reuse but can create fragile hierarchies; favour composition when the is-a relation is weak.

## The super Keyword and protected Members
`super` refers to the parent part: `super.field`, `super.method()`, `super(args)` to call a parent constructor. It must be the first statement when calling a constructor. `protected` members are visible in the same package and to subclasses in other packages. A subclass can extend a method by calling super.method() and adding behaviour.

## Calling Order of Constructors
When a subclass object is created, construction runs top-down: the superclass constructor executes before the subclass constructor, and field initialisers run before each constructor body. If no explicit `super(...)` is written, the compiler inserts `super()`, which requires a no-argument parent constructor. This order ensures the parent state exists before the child initialises.

## Method Overriding and Dynamic Method Dispatch
Overriding redefines an inherited method with the same signature in the subclass. The JVM resolves instance method calls at runtime based on the actual object type (dynamic dispatch), so a superclass reference can invoke subclass behaviour: `Animal a = new Dog(); a.speak();` calls Dog's speak(). Overriding requires compatible return types, no more restrictive access, and cannot throw broader checked exceptions. Overloading is compile-time; overriding is runtime.

## Using final with Inheritance
A `final` method cannot be overridden; a `final` class cannot be extended (e.g. String); a `final` variable cannot be reassigned. These restrictions support security and invariants, and let the compiler optimise. Applying final to a class intentionally blocks inheritance-based extension.

## Quick self-check
1. What is the difference between overloading and overriding? Overloading = same name, different parameters, same class, compile-time; overriding = same signature in a subclass, runtime.
2. What is dynamic method dispatch? Runtime selection of the overridden method based on the actual object type.
3. Which constructor runs first when a subclass object is created? The superclass constructor, before the subclass constructor body.

