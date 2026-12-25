# M A N A G E M E N T O F Software Systems (CST309) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from design into implementation and quality control: UML-based object-oriented design, design patterns, open-source licensing, review techniques and the full range of testing strategies. It ends with DevOps, code management and software evolution.

## Object-Oriented Design Using UML

Object-oriented design models a system as collaborating objects.

- **Class diagram:** classes, attributes, operations, associations, multiplicity, inheritance, aggregation/composition.
- **Use case diagram:** actors and system functions.
- **Sequence diagram:** message ordering between objects over time.
- **State diagram / activity diagram:** behaviour and workflows.
- Design principles: encapsulation, inheritance, polymorphism, single responsibility, open–closed.

## Design Patterns

Reusable solutions to recurring design problems.

- **Creational:** Singleton, Factory Method, Abstract Factory.
- **Structural:** Adapter, Decorator, Facade, Composite.
- **Behavioural:** Observer, Strategy, Iterator, Template Method, Command.
- A pattern is described by its name, context, problem, forces, solution and consequences.

**Exam tip:** be able to sketch one pattern's class diagram and explain when to use it.

## Implementation Issues and Open-Source Development

- Reuse (libraries, frameworks, components), configuration management, host-target development and language choice.
- **Open-source licensing:**
  - **GPL:** derivative works must also be GPL (copyleft); distributing binaries requires source.
  - **LGPL:** allows linking with non-LGPL software under conditions; library-level copyleft.
  - **BSD/MIT-style:** permissive, allowing proprietary derivatives with attribution.
- Open-source development relies on maintainers, forges (GitHub), issue trackers, pull requests and community review.

## Review Techniques

- **Cost impact of defects:** the cost of fixing a defect grows by orders of magnitude the later it is found (requirements < design < coding < testing < operation).
- **Code review and statistical analysis:** inspect code against checklists; track defect density and defect types.
- **Informal review:** peer walkthrough, no formal record.
- **Formal Technical Review (FTR):** reviewers, a moderator, a producer, a recorder; phases are preparation, overview, individual preparation, inspection meeting, rework and follow-up.
- **Post-mortem evaluation:** analyse a completed project or release to improve the process.

## Software Testing Strategies

- **Unit testing:** individual components against their specification, often with stubs/drivers.
- **Integration testing:** combining units; top-down (stubs), bottom-up (drivers), sandwich, or continuous integration.
- **Validation testing:** does the assembled product meet customer requirements?
- **System testing:** full system including hardware, performance, security, stress and recovery.
- **Debugging:** locating and fixing the cause of failures (divide and conquer, breakpoints, regression tests).

## White Box, Path and Control Structure Testing

- **White box testing** uses knowledge of internals.
  - Statement, branch/decision and condition coverage.
  - **Path testing:** exercise all independent paths; the cyclomatic complexity V(G) = E − N + 2 (or number of predicates + 1) gives the number of basis paths.
  - **Control structure testing:** condition testing, data-flow testing, loop testing (skip, once, twice, typical, max, max + 1).
- Tiny example: a function with two independent if statements has V(G) = 3, so three basis paths.

**Exam tip:** compute cyclomatic complexity from a flow graph and list the independent paths.

## Black Box Testing, Documentation and Help Facilities

- **Black box testing** derives tests from the specification: equivalence partitioning, boundary value analysis, decision tables, state transition testing, error guessing.
- **Documentation:** user manual, installation guide, help facilities, troubleshooting; tested for accuracy and usability.

## Test Automation, TDD, Security Testing

- **Test automation:** frameworks (JUnit), fixtures, regression suites, visible dashboards; reduces cost of repeated execution.
- **Test-driven development:** write a failing test, make it pass, refactor (red–green–refactor).
- **Security testing:** authentication, authorisation, input validation, injection, session management, penetration testing.

## Overview of DevOps and Code Management

- **Code management:** version control (Git), branching strategies (feature branch, trunk-based), merging, tags.
- **DevOps automation:** infrastructure as code, automated builds and tests.
- **CI/CD/CD:** continuous integration (merge and test frequently), continuous delivery (always releasable), continuous deployment (automatically to production).
- **Software evolution:** change-driven maintenance in four categories: corrective, adaptive, perfective and preventive; Lehman's laws describe increasing complexity unless actively managed.

## Quick self-check

1. What does GPL require when distributing modified software? Release the modified source under GPL.
2. What is cyclomatic complexity? The number of linearly independent paths, V(G) = E − N + 2.
3. What is the TDD cycle? Red (failing test), green (make it pass), refactor.
