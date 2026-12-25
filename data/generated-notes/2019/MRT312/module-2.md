# Object Oriented Programming (MRT312) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module develops the core of Java's object model: classes, objects, methods, constructors, static and final members, inheritance and polymorphism, abstract classes, packages and interfaces.

## Classes, objects and methods
A class is a blueprint; an object is an instance with state (fields) and behaviour (methods).
- `class Box { double w, h; double volume() { return w * h; } }`
- Objects are created with `new`; reference variables point to them.
- Methods define behaviour and may return values or `void`.
- Fields have default values; local variables must be initialized before use.
**Exam tip:** Distinguish instance members (per object) from static members (per class).

## Constructors and the this keyword
Constructors initialize objects and have the same name as the class.
- No return type; called automatically by `new`.
- Overloaded constructors accept different parameter lists.
- `this` refers to the current object; `this(...)` calls another constructor of the same class.
- If no constructor is declared, Java provides a default no-argument constructor.
**Exam tip:** `this(...)` must be the first statement in a constructor.

## Method overloading and object parameters
Overloading provides multiple methods with the same name but different signatures.
- The compiler selects the method by parameter types (not return type).
- Objects are passed by reference value: the method can modify the object's fields, but reassigning the parameter does not affect the caller's variable.
- Methods can return objects, enabling chaining and factory patterns.
- Arrays and objects behave like references; primitives are passed by value.
**Exam tip:** Java is always pass-by-value; for objects, the value passed is the reference.

## Static members, final variables and inner classes
These modifiers control ownership and mutability.
- `static` fields and methods belong to the class, shared by all instances; `static` can be accessed without an object.
- `final` variables cannot be reassigned; `final` methods cannot be overridden; `final` classes cannot be extended.
- Inner classes are declared inside another class; non-static inner classes hold an implicit reference to the outer instance.
- `static` nested classes do not need an outer instance.

## Inheritance: super, protected, constructor order
Inheritance extends a class: `class Sub extends Super`.
- `super` accesses the parent's members; `super(...)` calls the parent constructor and must come first.
- `protected` members are visible within the package and to subclasses.
- Constructor order: superclass constructor runs before the subclass constructor body.
- Method overriding replaces the superclass method with a compatible signature.
**Exam tip:** Remember the construction order: static init, super constructor, instance init, subclass constructor.

## The Object class, abstract classes and final with inheritance
Every Java class implicitly extends `Object`.
- Useful `Object` methods: `toString()`, `equals()`, `hashCode()`, `getClass()`.
- Abstract classes may contain abstract methods (no body) that subclasses must implement; they cannot be instantiated.
- `final` in inheritance prevents further overriding or extension.
- Dynamic dispatch selects overridden methods at runtime.

## Packages and interfaces
Packages group related classes; interfaces define contracts.
- `package p;` declares a package; `import` brings classes into scope; the classpath locates compiled packages.
- An interface declares method signatures (and default/static/private methods in modern Java) and constants.
- A class `implements` one or more interfaces, while it `extends` only one class.
- Interfaces enable polymorphism without a class hierarchy; common examples are `Runnable`, `Comparable`, `Serializable`.
**Exam tip:** A class can implement many interfaces but extend only one class.

## Quick self-check
1. Can a constructor return a value? Answer: No; constructors have no return type.
2. What is the difference between overloading and overriding? Answer: Overloading is same name with different parameters in one class; overriding replaces an inherited method with the same signature.
3. Can an abstract class be instantiated? Answer: No.
