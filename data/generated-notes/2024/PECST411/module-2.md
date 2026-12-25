# Software Engineering (PECST411) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module moves from requirements to design. It covers software architecture and common architectural patterns, the coupling/cohesion criteria for good modular structure, object-oriented modelling with UML, and design patterns that capture reusable solutions. Case studies such as the Ariane launch failure, an ATM, and a voice-mail system show why design decisions matter.

## Software architecture
Software architecture is the overall structure of a system: its components, their externally visible properties, and the relationships among them. It is important because it fixes the major quality attributes (performance, security, modifiability, availability) early, guides team organization, and is costly to change later.

Common architecture patterns:
- **Component and Connector** - organizes a system as components (processing) joined by connectors (calls, pipes, events).
- **Layered** - strict layers (presentation, business, persistence) where each depends only on the layer below; promotes separation and reuse.
- **Repository** - a central data store shared by components; good for data-intensive systems, but the store can become a bottleneck.
- **Client-Server** - clients request services from a server; simple and scalable for many clients.
- **Publish-Subscribe** - publishers emit events, subscribers react; supports loose coupling and asynchronous communication.

## Functional independence: cohesion and coupling
Functional independence means each module does one job with minimal dependence on others. It is measured by:
- **Cohesion** (within a module): how closely its responsibilities relate. High cohesion is good; aim for functional cohesion.
- **Coupling** (between modules): how strongly modules depend on each other. Low coupling is good; prefer data coupling over content or control coupling.

**Exam tip:** "High cohesion, low coupling" is the standard answer; the Ariane 5 failure illustrates reuse of untested numeric assumptions across environments - a design and testing failure, not a coding typo.

## Object-oriented design with UML
UML provides diagrams for both views:
- **Static models** - Class diagram (classes, attributes, methods, associations, multiplicity, generalization, aggregation/composition), deployment and component diagrams.
- **Dynamic models** - Use case diagram (actors and system functions), Sequence diagram (objects exchanging messages over time), State diagram (states of one object and transitions triggered by events), Activity diagram (workflow).

Relationships: association, dependency, generalization (is-a), aggregation (weak has-a), composition (strong has-a). **Exam tip:** In a sequence diagram, read the lifelines vertically as time and the arrows as messages; in a state diagram, ask what event moves the object between states.

Case studies: an ATM (states: idle, card inserted, PIN entered, transaction) and a voice-mail system (message recording, playback, deletion) are classic exercises in use-case, sequence, and state modelling.

## Design patterns
Patterns are named, reusable solutions to recurring design problems.
- **MVC** - separates Model (data), View (presentation), Controller (input); the observer pattern often links model and view.
- **Creational** - Factory Method (subclass decides the class), Abstract Factory (families of related products), Singleton (one instance), Prototype (clone an example), Builder (step-by-step construction).
- **Structural** - Adapter (convert an interface), Bridge (separate abstraction from implementation), Proxy (stand-in), Composite (tree of parts), Decorator (add responsibilities dynamically), Façade (simple interface to a subsystem), Flyweight (share intrinsic state).
- **Behavioral** - e.g. Observer, Strategy, Command, Template Method; they describe how objects interact and distribute responsibility.

**Exam tip:** Name the pattern, state its intent, and give one concrete example - that is usually how marks are earned.

## Quick self-check
1. Which is preferable: high cohesion or high coupling?
   - High cohesion; coupling should be low.
2. Which UML diagram shows messages between objects in time order?
   - The sequence diagram.
3. Which pattern ensures a class has exactly one instance?
   - Singleton.
