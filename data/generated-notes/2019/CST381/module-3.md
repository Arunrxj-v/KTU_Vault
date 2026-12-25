# Concepts In Software Engineering (CST381) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers implementation and quality assurance after design: OO implementation with UML and patterns, open-source licensing, reviews, testing strategies, test automation and DevOps, and finally software evolution and maintenance.

## Object-Oriented Design and Implementation
- **UML-based OO design:** use class diagrams for structure, sequence/communication diagrams for interaction, state machines for behaviour, and use case diagrams for scope.
- **Design patterns:** reusable solutions to recurring design problems - creational (Singleton, Factory), structural (Adapter, Decorator), behavioural (Observer, Strategy). Patterns improve communication and flexibility but add indirection.
- **Implementation issues:** reuse, configuration management, fault handling, platform dependence, and performance tuning.

## Open-Source Development and Licensing
- **GPL:** copyleft - derivative works distributed must be under the GPL with source available.
- **LGPL:** weaker copyleft, aimed at libraries; linking is allowed without releasing the whole program under LGPL.
- **BSD:** permissive - allows reuse in proprietary works with attribution and no warranty.
- **Exam tip:** Compare copyleft vs permissive in one sentence each, and note the implication for a company embedding the code.

## Review Techniques
- **Cost impact of defects:** defects found later cost far more - fixing in maintenance can cost orders of magnitude more than at requirements time.
- **Code review and statistical analysis:** inspections with checklists; defect rate analysis to improve process.
- **Informal review:** desk checking or walkthrough, no formal record.
- **Formal Technical Review (FTR):** structured inspection with roles (moderator, author, reviewers, recorder), preparation, meeting, and rework; produces an inspection report.
- **Post-mortem evaluation:** after a project or release, identify lessons learned.

## Software Testing Strategies
- **Unit testing:** individual components in isolation (often with mocks/stubs).
- **Integration testing:** interfaces between components - top-down, bottom-up, sandwich, and continuous integration approaches.
- **Validation testing:** does the system meet requirements (black-box acceptance/UAT)?
- **System testing:** end-to-end behaviour in the target environment, including performance, security, and recovery.
- **Debugging:** locate and fix a defect - reproduce, narrow, hypothesize, fix, verify, regression-test.

## White Box and Black Box Testing
- **White box testing:** uses internal structure - statements, branches, paths.
- **Path testing:** exercise every independent path; cyclomatic complexity V = E − N + 2 (edges − nodes + 2) gives a basis for test cases.
- **Control structure testing:** condition testing, data-flow testing, loop testing.
- **Black box testing:** from specification only - equivalence partitioning, boundary value analysis, decision tables, error guessing.
- **Testing documentation and help facilities:** test plans, test cases, defect reports, and user help should be tested too.

## Test Automation, TDD and Security Testing
- **Test automation:** repeatable regression suites, frameworks (xUnit), CI integration; trade-off is maintenance cost of the test code.
- **Test-driven development:** red → green → refactor - write a failing test, make it pass, refactor. Improves design and regression safety.
- **Security testing:** authentication, authorization, input validation, injection, session handling; static analysis and penetration testing.

## DevOps and Code Management
- **Code management:** version control (Git), branching strategies, code review, merge policies.
- **DevOps automation:** infrastructure as code, automated builds and deployments.
- **CI/CD/CD:** continuous integration (merge and build often), continuous delivery (always releasable), continuous deployment (automatically to production).

## Software Evolution and Maintenance
Software must change as requirements and environments change.
- Types of maintenance: corrective, adaptive, perfective, preventive.
- Evolution processes: change request → impact analysis → implementation → release.
- Legacy systems are high-value, high-cost assets; refactoring and re-engineering are alternatives to replacement.

## Quick self-check
1. Which license forces released modifications to stay open source? - GPL (copyleft).
2. Cyclomatic complexity of a flow graph with 9 edges and 7 nodes? - 9 − 7 + 2 = 4.
3. What are the three TDD steps? - Red, green, refactor.
