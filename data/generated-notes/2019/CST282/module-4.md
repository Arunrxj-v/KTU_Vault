# Programming Methodologies (CST282) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Object-oriented programming models a program as interacting objects, while event-driven programming responds to user or system events. This module covers the core OOP concepts, class design, and exception handling.

## Object-Oriented Concepts

**Definition:** A paradigm that organizes software as objects - data together with the operations on it - described by classes.

- Encapsulation: bundling data and methods, hiding internal state behind an interface (private fields, public methods).
- Inheritance: a child class reuses and extends a parent class ("is-a" relationship).
- Polymorphism: one interface, many implementations - method overriding and overloading.
- Abstraction: exposing only essential features, for example through abstract classes or interfaces.

**Exam tip:** Give a real-world example per concept, such as `Car` inherits `Vehicle` and overrides `start()`.

## Classes, Objects and Constructors

- A class is a blueprint; an object is an instance created from it.
- A constructor initializes a new object and has the same name as the class (in C++/Java); a destructor cleans up.
- `this`/`self` refers to the current object; `static` members belong to the class rather than an instance.
- Access modifiers (private, protected, public) control visibility.

**Exam tip:** Draw a simple class diagram with attributes, methods and access modifiers.

## Exception Handling and Event-Driven Programming

**Definition:** Exception handling lets a program respond to runtime errors without crashing; event-driven programming structures execution around events such as clicks or messages.

- `try` contains risky code, `catch` handles specific exceptions, `finally` runs regardless.
- Good practice: catch specific exceptions, log them, and release resources; avoid empty catch blocks.
- `raise` re-throws an exception, and custom exception classes give domain errors meaningful names.
- Event-driven model: an event loop waits for events and dispatches them to handlers (GUI, web, embedded systems).
- Events are often queued, so long-running handlers block the interface - use background work where needed.

**Exam tip:** Show one try-catch-finally example and name two events in a GUI application.

## Quick self-check

1. Define encapsulation. (Combining data and methods while hiding internal state behind an interface.)
2. What is method overriding? (Replacing a parent-class method with a child-specific implementation.)
3. What does a `finally` block do? (It runs whether or not an exception occurred, typically for cleanup.)
