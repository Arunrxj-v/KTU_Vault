# Introduction To Software Testing (CST382) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module establishes the vocabulary and mindset of software testing: why we test, what a test can and cannot prove, and how testing fits into the development life cycle. It covers the classical principles, the distinction between verification and validation, the V-model, and the basic process and levels that later modules refine into concrete techniques.

## Testing Objectives
Software testing is the process of exercising a program with planned inputs and comparing observed behaviour with expected behaviour. Its objectives are to:
- find defects as early as possible and reduce the risk of failure in operation;
- provide information for decision-making about release readiness;
- verify that requirements are met and validate that the product serves user needs;
- build confidence and prevent defects by feeding results back into design and coding.
Testing is not the same as debugging: a test exposes a failure, while debugging locates and fixes the underlying fault.

## Testing Principles
- Testing shows the presence of defects, never their absence.
- Exhaustive testing is impossible; risk analysis and prioritization decide what to test.
- Early testing saves cost: defects found in requirements cost far less than the same defects found after release.
- Defects cluster: a small number of modules usually contain most faults (Pareto principle).
- Tests wear out: the pesticide paradox says repeated tests stop finding new bugs, so they must be reviewed.
- Testing is context dependent: a medical device and a game need different rigor.
- The absence-of-errors fallacy: a bug-free program that does not meet user needs is still a failure.
**Exam tip:** Be able to name and briefly explain each principle; "testing shows presence, not absence" is the most commonly asked.

## Testability
Testability is how easily software can be tested. It depends on:
- **Observability:** outputs and internal states can be inspected.
- **Controllability:** inputs and preconditions can be set precisely.
- **Decomposability:** components can be isolated and tested separately.
- **Simplicity, stability and understandability** of the design and requirements.
A design with clear interfaces, logging, and few hidden dependencies is more testable and cheaper to test.

## Verification and Validation
**Verification** answers "Are we building the product right?" - it checks conformance to specifications (reviews, walkthroughs, static analysis, unit tests). **Validation** answers "Are we building the right product?" - it checks fitness for intended use (system and acceptance testing). Both are needed: a program can be verified against a wrong specification and still fail users.

## The V-Model
The V-model pairs each development phase with a corresponding test level:
`requirements -> acceptance testing`, `system design -> system testing`, `architecture design -> integration testing`, `detailed design -> unit testing`.
The left arm descends through design, the right arm ascends through testing. Test planning starts on the left arm, so acceptance criteria are written together with requirements.

## Error, Fault, Failure and the Testing Process
- **Error (mistake):** a human action that produces an incorrect result.
- **Fault (defect/bug):** the incorrect code or artifact left by the error.
- **Failure:** the observable deviation in behaviour caused when a fault is executed under particular conditions.
Testing cannot prove the absence of faults; it samples behaviour. The basic process is: plan -> design test cases -> prepare environment and data -> execute -> compare results -> log defects -> retest and report.

## Test Levels Overview
- **Unit testing:** individual functions or classes, usually white-box.
- **Integration testing:** interfaces and interactions between components.
- **System testing:** the whole system against requirements, often black-box.
- **Acceptance testing:** user or customer decides whether the product is acceptable (alpha/beta).
- **Regression testing:** repeats earlier tests after changes to ensure nothing broke.

## Quick self-check
1. *Difference between verification and validation?* - Verification checks conformance to specification ("right product built"), validation checks fitness for use ("right product built").
2. *What does the pesticide paradox mean?* - Repeated execution of the same tests eventually stops revealing new defects, so tests must be updated.
3. *Which V-model test level corresponds to detailed design?* - Unit testing.
