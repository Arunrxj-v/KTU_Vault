# Software Engineering (PECST411) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces software engineering as a disciplined, layered activity and surveys the classic process models used to organize development. It then covers requirements engineering: the kinds of requirements, how to elicit and validate them, feasibility analysis, and the structure of a good SRS. A library-management case study ties the requirements work to a concrete application.

## Software and software engineering
Software is not just code: it includes programs, data structures, and documentation. Its characteristics distinguish it from hardware: it is engineered rather than manufactured, does not wear out (though it deteriorates through maintenance changes), is flexible, and is largely intangible.

Software types include system software, application software, engineering/scientific software, embedded software, web applications, and AI-based software.

The layers of software engineering are:
- **Process** - the framework of activities that organizes development.
- **Methods** - technical "how to": analysis, design, coding, testing.
- **Tools** - automated support for the methods (IDEs, version control, test tools).
- **Quality focus** - the foundation: a commitment to quality drives the whole stack.

**Exam tip:** A process is *what* is done and in what order; a method is *how*; a tool automates.

## Process models
- **Waterfall:** sequential phases (requirements, design, code, test, maintenance) with heavy documentation. Good when requirements are stable; poor at accommodating change.
- **Prototype:** build a quick mock-up to clarify requirements, then refine. Good for unclear requirements; risk of the prototype becoming the product.
- **Spiral:** iterative, risk-driven; each loop has objective setting, risk analysis, development, and planning. Suited to large, high-risk projects.
- **Incremental:** delivers the system in usable increments, each adding functionality. Early value and easier testing of parts.
- **Agile:** iterative and adaptive, with working software and customer collaboration prioritized over documentation and contracts.

## Agile: values and principles
The Agile Manifesto values individuals and interactions, working software, customer collaboration, and responding to change over the corresponding heavy-weight alternatives. Principles include frequent delivery, welcome changing requirements, self-organizing teams, sustainable pace, and regular reflection. Scrum and XP are common implementations.

## Requirements engineering
Requirements fall into four useful categories:
- **Functional** - what the system must do ("issue a book").
- **Non-functional** - quality constraints (performance, security, usability, reliability).
- **User requirements** - stakeholder-facing statements of goals.
- **System requirements** - precise, technical specifications for developers.

## Elicitation, validation and feasibility
Elicitation techniques include interviews, questionnaires, observation, document analysis, brainstorming, prototyping, and use-case workshops. Requirement validation checks that requirements are correct, consistent, complete, unambiguous, and testable, through reviews, prototyping, and test-case generation.

Feasibility analysis examines whether to build it at all: **technical** (can it be built?), **economic** (cost-benefit), **operational** (will users accept it?), and **legal/schedule** feasibility.

## The SRS document
A good SRS is correct, unambiguous, complete, consistent, ranked for importance, verifiable, modifiable, and traceable. Typical structure: introduction and purpose, overall description, functional requirements, non-functional requirements, external interfaces, constraints, and assumptions.

**Exam tip:** For the library case study, list actors (librarian, member), functional needs (issue, return, fine calculation), and non-functional needs (response time, access control).

## Quick self-check
1. Which process model is most risk-driven?
   - The spiral model.
2. Give two non-functional requirements for a library system.
   - E.g. a search response under two seconds, and role-based access control.
3. What is the difference between user and system requirements?
   - User requirements are stakeholder-level goals; system requirements are precise technical specifications.
