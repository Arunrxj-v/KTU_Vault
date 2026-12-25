# Principles Of Object Oriented Techniques (ITT202) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module introduces the object-oriented model: why it emerged from procedural programming, what objects and classes are, and how abstraction and encapsulation shape software design. It also covers the basic mechanics of class definitions, constructors and object lifetime.

## From procedural to object-oriented programming

A procedural program is organized around functions operating on shared data; an object-oriented program is organized around objects that combine data and behavior.

Key points:
- Procedural design emphasizes algorithms and stepwise decomposition; OOP emphasizes data abstraction and responsibility assignment.
- OOP improves modularity, reuse, extensibility and maintainability for large systems.
- The classic pillars are **abstraction, encapsulation, inheritance and polymorphism**.
- OOP languages include C++, Java, Python and C#; each supports the model with different syntax.

**Exam tip:** A common question asks you to compare procedural and OOP approaches using a small example such as a bank account.

## Objects, classes and messages

A **class** is a blueprint; an **object** is an instance of a class. Classes define attributes (state) and methods (behavior); objects communicate by sending **messages** that invoke methods.

- Attributes are stored per object; methods are shared code.
- A message has a receiver, a method name and arguments.
- Object identity distinguishes an object even when its state equals another's.
- Encapsulation bundles state and the operations that maintain its invariants.

**Exam tip:** Define class vs object in one line each, then give an example: `class Student` vs `student1 = new Student()`.

## Abstraction and encapsulation

**Abstraction** exposes what an object does while hiding how it does it. **Encapsulation** is the mechanism: data is kept private and accessed through methods.

Key points:
- Access specifiers: `private` (class only), `protected` (class and derived), `public` (everyone).
- Public methods form the interface; private members form the implementation.
- Information hiding lets implementations change without breaking clients.
- Getters/setters should preserve invariants rather than blindly expose fields.

**Exam tip:** Explain the difference between abstraction (design concept) and encapsulation (language mechanism) - examiners often mark them separately.

## Classes, constructors and object lifetime

- A **constructor** initializes an object; it has the same name as the class, no return type, and can be overloaded. A **copy constructor** initializes from another object of the same class.
- A **destructor** (`~Class()`) releases resources when an object goes out of scope or is deleted.
- The `this` pointer refers to the current object inside a member function.
- Static members belong to the class, not to individual instances.
- Object creation order: members are constructed in declaration order before the constructor body runs.

**Exam tip:** Write a class with constructor overloading and explain shallow vs deep copy; deep copy is demanded whenever a class owns a pointer.

## Quick self-check

1. State the four pillars of OOP. - Abstraction, encapsulation, inheritance, polymorphism.
2. Class vs object? - A class is a template; an object is a concrete instance.
3. When is a copy constructor called? - When an object is initialized from another object (pass-by-value, return-by-value, explicit copy).
