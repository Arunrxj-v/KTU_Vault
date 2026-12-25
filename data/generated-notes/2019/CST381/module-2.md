# Concepts In Software Engineering (CST381) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers requirements engineering and software design: classifying requirements, eliciting and validating them, documenting them with use cases and SRS templates, and turning them into architectural and component-level designs. It ends with the Ariane 5 launcher failure as a design case study.

## Requirements: Functional and Non-functional
- **Functional requirement:** a service or behaviour the system must provide ("the user can search by ISBN").
- **Non-functional requirement:** a constraint on how the system performs it - product (performance, reliability, security), organizational (cost, delivery), or external (legal, interoperability).
- Non-functional requirements are often the hardest to verify; they should be measurable ("response < 2 s for 95% of queries").
- **Exam tip:** Classify examples correctly and rewrite a vague NFR into a testable one.

## Requirements Engineering Process
A cyclic process: elicitation → analysis/specification → validation → change management.
- **Elicitation:** interviews, questionnaires, observation, ethnography, document analysis, focus groups, prototyping.
- **Validation:** requirements reviews, prototyping, test-case generation; checks completeness, consistency, realism and verifiability.
- **Requirements change:** all requirements evolve; manage with change control, impact analysis and traceability.
- **Traceability matrix:** maps each requirement to design, code, and test cases; supports impact analysis and coverage audits.

## Documenting Requirements
- **Use cases:** actor + goal + main success scenario + alternate flows; developed by identifying actors, goals, and scenarios.
- **SRS template:** standard structure - introduction, overall description, specific requirements (functional, interfaces, performance, database, constraints), appendices.
- **Personas:** fictional representative users capturing goals and context.
- **Scenarios:** narrative examples of interaction, often concrete and story-like.
- **User stories:** short "As a <role>, I want <goal> so that <benefit>" statements, refined by feature identification and acceptance criteria.

## Design Concepts and Process
Design transforms requirements into a representation of the software.
- Context of software engineering: the design stage sits between requirements and implementation and must balance stakeholder needs with implementation constraints.
- **Design process:** architectural design → interface design → component design → data/structure design.
- **Design concepts:** abstraction, modularity, information hiding, encapsulation, separation of concerns, coupling and cohesion.
- **Design model:** data design, architectural design, interface design, component-level design, deployment design.

## Architectural Design
- **Software architecture:** overall structure - components and their relationships.
- **Architectural styles:** layered, client-server, pipe-and-filter, model-view-controller, repository, service-oriented.
- **Architectural considerations:** performance, security, availability, maintainability, and the trade-offs between them.
- **Exam tip:** Match a style to a problem (e.g. layered for an information system) and justify it with non-functional requirements.

## Component-Level Design
- A **component** is a modular building block with a provided interface and, sometimes, required interfaces.
- **Designing class-based components:** identify classes, attributes, operations, relationships (UML class diagrams, sequence diagrams).
- **Conducting component-level design:** define interfaces, data structures, algorithms, state, and error handling.
- **Web-app components:** distinguish server-side business logic, presentation components, client-side scripts, and data layer.
- **Design document template (IEEE Std 1016-2009):** design identification, stakeholder concerns, design views (context, composition, logical, dependency, information, interaction, state dynamics, interface, structure, deployment), design rationale. Views are the core idea: describe the design from multiple stakeholder perspectives.

## Case Study: Ariane 5 Launcher Failure
Ariane 5 exploded on its first flight (1996) after reusing Ariane 4 inertial reference software. The parameter (horizontal bias) exceeded its range in the faster Ariane 5 trajectory, causing an operand error. The software was not designed for Ariane 5 requirements and testing did not cover that trajectory; the exception handling shut down the guidance computers. Lessons: requirements must be re-validated for reuse, and design must include defensive error handling and adequate testing.

## Quick self-check
1. Is "the system must use HTTPS" functional or non-functional? - Non-functional (security constraint).
2. What does a traceability matrix link? - Requirements to design elements and test cases.
3. Which design view captures interaction? - The interaction view (e.g. sequence diagrams) in IEEE 1016 terms.
