# Concepts In Software Engineering (CST381) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces software engineering as a profession: what professional software development is, the process models used to build software, the core process activities, and how projects cope with change. It closes with agile methods and two case studies.

## Professional Software Development and Ethics
Software engineering is an engineering discipline concerned with all aspects of software production, from early specification to maintenance. Professional software is intended for use by others, is maintained over years, and must be reliable, efficient and acceptable.
- Attributes of good software: maintainability, dependability and security, efficiency, acceptability.
- The ACM/IEEE Software Engineering Code of Ethics asks practitioners to act in the public interest, keep competence, respect confidentiality, and be honest about capabilities and estimates.
- **Exam tip:** Distinguish "software product" (generic vs customised) and "professional" vs amateur development in one or two sentences.

## Software Process Models
- **Waterfall model:** sequential phases - requirements, design, implementation, testing, maintenance - each completed before the next. Document-driven and simple to manage, but inflexible: requirements are frozen early and feedback is slow.
- **Incremental development:** software is built in increments, each delivering user value. Requirements are prioritized and revisited, so change is cheaper; but process structure can be harder to document and manage.
- **Exam tip:** Know when each model fits: waterfall for stable, well-understood requirements (e.g. safety-critical contracts); incremental for evolving or unclear requirements.

## Process Activities
- **Software specification:** requirements elicitation, analysis, documentation and validation.
- **Software design and implementation:** architectural design, detailed design, coding.
- **Software validation:** verification and testing to show the system conforms to requirements.
- **Software evolution:** adapting and maintaining software after delivery.

## Coping with Change
Change is inevitable because requirements and business change.
- **Prototyping:** a partial version is built to clarify requirements or explore design options.
- **Incremental delivery:** user-valued increments are delivered, so feedback arrives early.
- **Boehm's Spiral Model:** risk-driven, iterative model with four quadrants per loop - objectives/alternatives, risk analysis, engineering, evaluation/planning. Best where risk is high; each loop ends in a decision on the next iteration.

## Agile Software Development
- Agile methods favour individuals and interactions, working software, customer collaboration and responding to change (four values of the manifesto), supported by principles such as short iterations, continuous delivery and self-organizing teams.
- Techniques: user stories, pair programming, test-driven development, continuous integration, refactoring.
- Agile project management: iteration planning, daily stand-ups, burn-down charts, retrospectives.

## Case Studies
- **Insulin pump control system:** safety-critical embedded software; shows the need for formal-ish requirements and rigorous verification, since a failure can injure a patient.
- **Mentcare:** patient information system for mental-health care; illustrates requirements conflicts, privacy concerns and incremental delivery.
- **Exam tip:** Use each case to illustrate a software engineering principle, not to recite product trivia.

## Quick self-check
1. Which model is risk-driven and iterative? - Boehm's spiral model.
2. What are the four core process activities? - Specification, design/implementation, validation, evolution.
3. Give one reason to prefer incremental over waterfall. - Requirements can evolve and feedback arrives earlier.
