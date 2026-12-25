# Principles Of Object Oriented Techniques (ITT202) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Good object-oriented code is not just about syntax - it is about modelling the problem and managing dependencies. This module introduces UML class modelling, the SOLID design principles and a first look at design patterns, with attention to cohesion and coupling.

## UML class modelling

The UML class diagram is the standard static view of an OO design.

- A class box has three compartments: name, attributes, operations.
- Visibility markers: `+` public, `-` private, `#` protected, `~` package.
- Relationships:
  - **Association** - structural link (plain line, often with multiplicity 1..*).
  - **Aggregation** - weak "has-a" (hollow diamond); part can outlive the whole.
  - **Composition** - strong "has-a" (filled diamond); part dies with the whole.
  - **Inheritance/generalization** - solid line with hollow triangle.
  - **Dependency** - dashed arrow for temporary use.
- Multiplicity, roles and navigability add detail.

**Exam tip:** For a given scenario (library, ATM), identify classes, attributes and relationships; correctly choosing aggregation vs composition earns easy marks.

## SOLID principles

- **S - Single Responsibility:** a class should have one reason to change.
- **O - Open/Closed:** open for extension, closed for modification.
- **L - Liskov Substitution:** subtypes must be usable wherever the base type is expected.
- **I - Interface Segregation:** many small interfaces beat one fat interface.
- **D - Dependency Inversion:** depend on abstractions, not concretions.

Key points:
- Violations show up as god classes, fragile inheritance and hard-to-test code.
- Each principle reduces coupling or increases cohesion.

**Exam tip:** Given a code snippet, name the violated principle and propose a refactoring - a very typical exam pattern.

## Cohesion and coupling

- **Cohesion** measures how focused a module is; high cohesion (functional) is good.
- **Coupling** measures interdependence between modules; low coupling is good.
- Ideal: high cohesion, low coupling.
- Types of cohesion range from coincidental (worst) to functional (best); coupling ranges from content (worst) to data/message (best).

**Exam tip:** Rank cohesion and coupling types; examiners like the classification lists.

## Introduction to design patterns

Patterns are reusable solutions to recurring design problems.

- **Creational:** Factory Method, Abstract Factory, Singleton, Builder.
- **Structural:** Adapter, Decorator, Facade, Composite.
- **Behavioral:** Observer, Strategy, Command, Iterator.

Key points:
- **Singleton** ensures one instance with a private constructor and a static accessor.
- **Factory** hides object creation behind an interface.
- **Observer** implements one-to-many notification (event listeners, MVC views).
- **Strategy** swaps algorithms at run time via composition.

**Exam tip:** For one pattern, give intent, a UML sketch and a short code fragment; do not confuse Singleton (one instance) with Factory (object creation).

## Quick self-check

1. Aggregation vs composition? - Weak vs strong ownership; composition ties the part's lifetime to the whole.
2. State two SOLID principles. - SRP and LSP (any two with explanations).
3. Which pattern notifies many objects of a state change? - Observer.
