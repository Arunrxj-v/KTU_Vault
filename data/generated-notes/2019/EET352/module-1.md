# OBJECT ORIENTED PROGRAMMING (EET352) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces software design approaches and object-oriented modelling with UML, followed by the fundamentals of Java. It contrasts functional-oriented and object-oriented design, illustrates UML use-case and class diagrams, and describes Java's structure, compilation model and lexical rules. These ideas prepare the ground for actual Java programming.

## Approaches to Software Design
- Functional-oriented design decomposes the problem into functions and procedures, keeping data separate from processing.
- Object-oriented design models the system as interacting objects that combine data and behaviour.
- OO advantages: reusability, maintainability, extensibility and a closer mapping to real-world entities.
- Both approaches may be combined in practice, with OO dominating modern application design.

## Case Study: Automated Fire Alarm System
- Objects: smoke/heat sensors, alarm siren, control panel and sprinkler.
- The sensor object detects a condition and notifies the controller; the controller decides whether to sound the alarm.
- Responsibilities are localised: a sensor knows how to sense, the panel knows the policy.
- This modularity makes the design easy to extend, e.g. adding a sprinkler actuator without changing the sensor.

## Basic Object-Oriented Concepts
- Class: a blueprint defining attributes (data) and methods (behaviour).
- Object: an instance of a class.
- Encapsulation: binding data and methods together and hiding internals.
- Inheritance: deriving a new class from an existing one, reusing its members.
- Polymorphism: one interface, many implementations (overloading and overriding).
- Abstraction: exposing only the essential features of an entity.

## UML Diagrams: Use Case and Class Diagrams
- UML (Unified Modeling Language) is a standard graphical notation for modelling software.
- Use case diagram: actors (users or external systems) and the services (use cases) they invoke; relationships include include and extend.
- Class diagram: classes with attributes, operations and relationships (association, aggregation, composition, inheritance), including multiplicities.
- Other UML diagrams include sequence, activity and state diagrams.

**Exam tip:** Draw a class diagram for a small system and label relationships and multiplicities correctly.

## Introduction to Java
- Java buzzwords: simple, object-oriented, distributed, robust, secure, architecture-neutral, portable, interpreted, high-performance, multithreaded and dynamic.
- Java program structure: package declaration, imports, class definitions, methods and statements; execution begins at main().
- The Java compiler (javac) converts source code to bytecode rather than native machine code.
- Bytecode is executed by the Java Virtual Machine (JVM), giving platform independence ("write once, run anywhere").
- Comments: // single-line, /* multi-line */ and /** documentation */.

## Lexical Issues
- Tokens: identifiers, keywords, literals, operators and separators.
- Identifiers follow naming conventions (classes capitalised, variables camelCase, constants UPPER_CASE).
- Whitespace is ignored by the compiler; literals include integers, floating-point values, characters, booleans and strings.
- Java is case-sensitive.

## Quick self-check
1. What is a use case diagram used for? → Showing actors and the services (use cases) they interact with.
2. Why is Java called platform-independent? → Source compiles to bytecode executed by the JVM on any platform.
3. List three Java buzzwords. → Object-oriented, portable, multithreaded.
