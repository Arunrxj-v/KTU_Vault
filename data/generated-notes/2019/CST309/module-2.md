# M A N A G E M E N T O F Software Systems (CST309) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the requirements stage in depth: types of requirements, elicitation, validation, traceability, and the artefacts used to record them (use cases, SRS, personas, scenarios, user stories). It then introduces design concepts, architectural and component-level design, and a documented design template.

## Functional and Non-functional Requirements

- **Functional requirements** describe services the system should provide, reactions to inputs, and behaviour in situations. Example: "The system shall let a user reset a password by email."
- **Non-functional requirements** constrain the system: performance, security, reliability, usability, availability, maintainability. They are often more critical and can affect the architecture. Example: "The login page shall respond within 1 second for 1000 concurrent users."
- Non-functional requirements may be measurable product, organisational or external requirements.

**Exam tip:** distinguish clearly with examples; vague NFRs ("user friendly") should be made measurable.

## Requirements Engineering Processes

- **Feasibility study:** technical, economic and operational viability.
- **Requirements elicitation and analysis**
- **Requirements specification:** a definitive document (SRS).
- **Requirements validation:** checking the document.
- Requirements change management manages evolving requirements.

## Requirements Elicitation

Gathering requirements from stakeholders, who often do not know what they want.

- Techniques: interviews (closed/open), questionnaires, observation/ethnography, document analysis, focus groups, prototyping, workshops.
- Stakeholders include end users, customers, domain experts, regulators and developers.
- Problems: stakeholders' conflicting needs, political factors, domain knowledge gaps.

## Requirements Validation

Checking that requirements actually define the system the customer wants.

- Validity (does it meet real needs), consistency (no conflicts), completeness, realism (implementable) and verifiability (testable).
- Techniques: requirements reviews/inspections, prototyping, test-case generation.

## Requirements Change and Traceability Matrix

Requirements change because business, technology and users change.

- Change management should evaluate each proposed change's cost and impact before acceptance.
- A **traceability matrix** maps requirements to design elements, code and test cases, so impact analysis and coverage checks become possible.

## Developing Use Cases, SRS Template, Personas, Scenarios, User Stories, Feature Identification

- **Use cases:** actor–system interactions toward a goal; include preconditions, main flow, alternate flows, postconditions.
- **SRS template (IEEE 830 style):** introduction (purpose, scope, definitions), overall description (product perspective, functions, user characteristics, constraints), specific requirements (functional, interfaces, NFRs), appendices and index.
- **Personas:** fictional representative users capturing goals and context.
- **Scenarios:** narrative examples of a user interacting with the system.
- **User stories:** short "As a <role>, I want <goal>, so that <benefit>", with acceptance criteria.
- **Feature identification:** grouping related stories into features for planning.

## Design Concepts and the Design Process

- **Design within software engineering:** taking requirements to a representation that can be built.
- **Process:** architectural design, interface design, component design, database design.
- **Concepts:** abstraction, modularity, information hiding, functional independence (cohesion high, coupling low), refinement, aspect separation.
- **Design model:** data design, architectural design, interface design, component-level design, deployment.

## Architectural Design

- **Software architecture:** the overall structure of a system, its components and their relationships.
- **Styles:** layered, client–server, pipe-and-filter, MVC, repository, event-driven, microservices.
- **Considerations:** performance, security, availability, maintainability, scalability, and the quality attributes the architecture must satisfy.

## Component-Level Design

- A **component** is a modular, deployable, replaceable part of a system with a defined interface.
- Designing class-based components: identify classes, define attributes, operations, interfaces, dependencies and visibility.
- Conducting component-level design: check that each component realises a requirement, respects interfaces and is cohesive.
- Web-app components add server pages, client logic and database layers.
- **Design document template (IEEE 1016-2009):** defines design views such as context, composition, logical, dependency, information, interface, structure, interaction, state dynamics, algorithm, resource and deployment.

**Exam tip:** know the IEEE 1016 design views at a high level and be able to name the SRS sections.

## Case Study: Ariane 5 Launcher Failure

Ariane 5 exploded in 1996 shortly after launch. The inertial reference system reused software from Ariane 4, where horizontal velocity values fitted in 16 bits; on Ariane 5 the larger values overflowed, causing an operand error and shutdown of both units. The failure illustrates inadequate requirements reuse, missing validation of assumptions, and the danger of reusing software outside its validated context.

## Quick self-check

1. Give an example of a non-functional requirement. "The system shall encrypt all stored passwords."
2. What is a traceability matrix used for? Linking requirements to design, code and tests for impact analysis and coverage.
3. Why did Ariane 5 fail? Reused Ariane 4 software overflowed on a larger value it was never validated for.
