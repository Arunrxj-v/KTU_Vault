# Introduction To Software Testing (CST382) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from individual techniques to the levels at which testing is organized across the life cycle. It covers unit, integration, system and acceptance testing, the strategies for assembling components, and the special-purpose types - regression, performance, usability and security - that are run on complete systems.

## Unit Testing
Unit testing verifies the smallest testable unit (function, method, class) in isolation.
- Performed by developers, usually with white-box techniques and frameworks such as JUnit, pytest or NUnit.
- Needs stubs and drivers to replace collaborators: a **stub** returns canned values for called modules; a **driver** calls the unit under test.
- Focuses on correct logic, boundary conditions, error handling and interface contracts.
- Should be automated and fast so it can run on every commit.

## Integration Testing
Integration testing checks interfaces and interactions between units and subsystems. Main strategies:
- **Big-bang:** integrate everything at once and test. Simple but hard to localize failures.
- **Top-down:** start with the main module and replace lower modules with stubs; high-level logic and control flow are tested early, but low-level details come late.
- **Bottom-up:** start with the lowest modules using drivers; low-level functionality is tested early, but the overall system appears late.
- **Sandwich (hybrid):** combine top-down and bottom-up, meeting in the middle.
- **Incremental:** add one component at a time and retest - better fault isolation.
Other approaches include call-graph based, path-based and backbone integration. Interface mismatches - wrong types, parameter order, timing, protocol errors - are the main targets.
**Exam tip:** Compare top-down and bottom-up in a table (stubs vs drivers, when the working system exists, fault isolation) - a very common question.

## System Testing
System testing evaluates the complete, integrated system against functional and non-functional requirements, typically black-box and in an environment close to production.
- Functional: features, workflows, error handling, recovery.
- Non-functional: performance (load, stress, endurance), security, usability, compatibility, reliability, localization.
It is driven by requirements and use cases and is performed by an independent test team.

## Acceptance Testing
Acceptance testing decides whether the customer will accept the system.
- **User acceptance testing (UAT):** real users check business processes.
- **Alpha testing:** at the developer's site, by internal staff or a selected user group, controlled environment.
- **Beta testing:** at the user's site by real users, uncontrolled environment; feedback is collected before release.
- **Operational/contract and regulatory acceptance** may also apply in safety-critical domains.

## Regression Testing
Regression testing re-executes a subset of existing tests after a change (code, configuration, environment) to ensure that working behaviour has not broken.
- Test selection, prioritization and minimization reduce cost.
- Ideally automated in a continuous integration pipeline.
- A good regression suite is a safety net for refactoring and maintenance.

## Special-Purpose Testing
- **Performance testing:** response time and throughput; load testing (expected load), stress testing (beyond limits), endurance/soak testing (long duration), spike testing.
- **Usability testing:** how easily real users achieve goals; measured by effectiveness, efficiency and satisfaction.
- **Security testing:** authentication, authorization, input validation, injection, session handling, confidentiality.
- **Compatibility and configuration testing:** browsers, devices, OS versions.
- **Recovery and reliability testing:** behaviour after failure.

## Quick self-check
1. *Which integration strategy needs drivers?* - Bottom-up integration.
2. *Difference between alpha and beta testing?* - Alpha is done at the developer's site in a controlled environment; beta is done by real users at their own sites.
3. *What is the purpose of regression testing?* - To confirm that a change has not broken previously working functionality.
