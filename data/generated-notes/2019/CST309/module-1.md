# M A N A G E M E N T O F Software Systems (CST309) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces software engineering as a profession: what professional software development is, the process models that organise it, and the activities every process contains. It then covers agile methods and two case studies that show why process choices matter.

## Introduction to Software Engineering

Software engineering is an engineering discipline concerned with all aspects of software production, from early specification to maintenance.

- **Professional software development** aims to produce useful software delivered on time and within budget, with quality and maintainability.
- Software products may be generic (sold to many customers) or customised (built for one customer).
- Important attributes: maintainability, dependability and security, efficiency, and acceptability.
- Software is intangible and does not wear out physically, but it does deteriorate as changes accumulate.

## Software Engineering Ethics

Engineers have obligations beyond their employer's interest.

- Confidentiality, competence, respect for intellectual property.
- Professional obligations: honesty about capabilities, avoidance of harm to others, responsible use of data.
- The ACM/IEEE-style codes of ethics state: act consistently with the public interest, be honest and trustworthy, and respect privacy.

## Software Process Models

A software process is a set of related activities that leads to a software product.

- **Waterfall model:** specification, design, implementation, testing and maintenance as distinct sequential phases; documentation-heavy; works when requirements are stable.
- **Incremental development:** interleaves specification, development and validation; delivers increments; more responsive to change.

**Exam tip:** the waterfall's weakness is accommodating change late; incremental development's weakness is architectural drift and the need for refactoring.

## Process Activities

- **Software specification:** understanding what system is needed and constraining the requirements.
- **Software design and implementation:** architecture, detailed design and coding.
- **Software validation:** checking the system meets its specification and customer needs (V&V: verification "built right", validation "right product").
- **Software evolution:** adapting and maintaining the software after delivery.

## Coping with Change

Change is inevitable because requirements move and businesses change.

- **Prototyping:** an early partial version clarifies requirements and usability.
- **Incremental delivery:** users get functionality early and feedback is fed into later increments.
- **Boehm's spiral model:** risk-driven, iterative; each loop has four sectors: determine objectives, identify and resolve risks, development and validation, and planning. The radius represents cost; the model emphasises risk analysis.

## Agile Software Development

Agile methods favour working software, customer collaboration, and responsiveness to change over heavy upfront documentation.

- **Agile manifesto values:** individuals and interactions over processes and tools; working software over comprehensive documentation; customer collaboration over contract negotiation; responding to change over following a plan.
- **Principles** include frequent delivery of working software, welcoming changing requirements, self-organising teams, and technical excellence.
- **Agile techniques:** user stories, sprint planning, continuous integration, test-driven development, pair programming, refactoring.
- **Agile project management:** planning is iterative, with a backlog and short time boxes.

## Case Studies

- **Insulin pump control system:** safety-critical, embedded; requirements must be validated formally and failure is dangerous; illustrates dependability, redundancy and the need for rigorous testing.
- **Mentcare:** a patient information system for mental health care; illustrates confidentiality, evolving requirements, and how incremental delivery and prototyping fit a multi-site healthcare setting.

## Quick self-check

1. What distinguishes incremental development from the waterfall? It interleaves specification, development and validation and delivers increments.
2. What is the driving idea of the spiral model? Risk-driven iteration.
3. Name two agile values. Working software over documentation; responding to change over following a plan.
