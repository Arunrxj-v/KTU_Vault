# Software Engineering (PECST411) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers what happens after design: writing readable code, reviewing and debugging it, testing it at several levels, automating delivery with DevOps, and maintaining the product over its life. It emphasizes that quality is built in through reviews and tests, not added at the end.

## Coding guidelines and code review
Good code is readable, consistent, and defensive. Guidelines cover naming conventions, meaningful comments, small cohesive functions, error handling, and adherence to a team style.
- **Code review** - a broad, peer examination of code for defects and design quality.
- **Code walkthrough** - an informal, author-led meeting where the code is explained step by step.
- **Code inspection** - a formal, checklist-driven review by a trained team, documented with defect records.

**Exam tip:** Distinguish them by formality: walkthrough (informal) < review (peer) < inspection (formal, checklist, records).

## Debugging methods
Debugging locates and removes the cause of observed failures:
- **Brute force** - dump memory/print statements and inspect.
- **Backtracking** - walk backwards from the failure point.
- **Cause elimination** - hypothesize causes and test them one by one, often with binary search through the code history.
- **Static analysis and debuggers** - breakpoints, stepping, watches.

A useful debugging strategy is to reproduce the bug deterministically first, then narrow the smallest failing case.

## Testing
Testing is planned at multiple levels:
- **Unit testing** - individual functions/classes, often white box, frequently automated with frameworks.
- **Integration testing** - how units combine: top-down, bottom-up, sandwich, big-bang; drivers and stubs are used.
- **System testing** - the whole product against requirements; types include functional, performance, stress, security, usability, and acceptance testing.
- **Regression testing** - reruns existing tests after changes to ensure nothing broke.

**Black box testing** derives tests from the specification (equivalence partitioning, boundary value analysis, decision tables). **White box testing** derives tests from the code structure (statement, branch, path coverage).

**Exam tip:** Boundary values are the highest-yield black-box technique: errors cluster at the edges of input ranges.

## DevOps and code management
Code management uses version control (branches, merges, tags) so that changes are traceable and reversible. DevOps automates the pipeline:
- **Continuous Integration (CI)** - merge and build/test frequently.
- **Continuous Delivery (CD)** - every change is releasable.
- **Continuous Deployment (CD)** - releases go to production automatically.

The Netflix case study illustrates cloud-native delivery: automated pipelines, observability, and resilience/chaos testing to keep a large streaming service available.

## Software maintenance
Maintenance consumes the majority of a product's lifetime cost:
- **Corrective** - fixing defects.
- **Adaptive** - responding to environment changes (OS, libraries, regulations).
- **Preventive** - improving future maintainability (refactoring, documentation).
- **Perfective** - enhancing functionality or quality at user request.

Boehm's maintenance models describe how maintenance effort changes over time. The legacy models picture effort as aging/decay of the system; the non-legacy models account for continued evolution and enhancement, reflecting that long-lived systems keep growing rather than simply decaying.

**Exam tip:** Classify a maintenance example by its motive: bug fix -> corrective; new OS -> adaptive; cleanup -> preventive; new feature -> perfective.

## Quick self-check
1. Which testing level checks how modules interact?
   - Integration testing.
2. Which black-box technique focuses on the edges of input ranges?
   - Boundary value analysis.
3. Installing a patch because the database vendor changed its API is which maintenance type?
   - Adaptive.
