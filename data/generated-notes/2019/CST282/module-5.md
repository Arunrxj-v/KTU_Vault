# Programming Methodologies (CST282) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Building software is a team effort: it needs a development process, testing, version control and documentation. This module surveys software development life-cycle models, quality practices and collaborative tools.

## Software Development Life Cycle (SDLC) Models

**Definition:** The SDLC is the structured process of planning, building, testing and maintaining software.

- Waterfall: sequential phases (requirements → design → coding → testing → deployment → maintenance); simple and document-driven but rigid to change.
- Iterative/incremental: repeated cycles deliver working parts early.
- Agile/Scrum: short sprints with continuous feedback; roles include product owner, Scrum master and team; artefacts include the product backlog and sprint backlog.
- Spiral and V-model emphasize risk analysis and verification/validation respectively.

**Exam tip:** Compare waterfall and agile on change handling, delivery timing, documentation and customer involvement.

## Testing and Debugging

- Levels: unit, integration, system and acceptance testing.
- Techniques: black-box (functional, based on inputs/outputs) and white-box (structural, based on code paths); test cases include normal, boundary and invalid values.
- Regression tests prevent old bugs from returning; automated test suites make this practical.
- Debugging strategies: print/trace statements, debugger breakpoints and stepping, rubber-duck explanation, bisection, and reading the error message carefully.

**Exam tip:** Define a test case as input + expected output + preconditions; mention boundary value analysis.

## Version Control and Documentation

- Version control tracks changes to files; Git is distributed, with commits storing snapshots and branches enabling parallel work.
- Core Git workflow: `git init`, `git add`, `git commit`, `git push`, and branching/merging for features.
- Documentation: README for setup and usage, docstrings/comments for code, and design documents; good commit messages explain *why*.
- Code review and coding standards improve quality and knowledge sharing.
- Continuous integration runs the automated tests on every commit, catching regressions early.

**Exam tip:** List the Git commands in order and explain what a merge conflict is.

## Quick self-check

1. Give one advantage and one disadvantage of waterfall. (Clear phases and documentation; but inflexible to changing requirements.)
2. Distinguish black-box and white-box testing. (Black-box tests behaviour without seeing code; white-box tests internal paths.)
3. What is a merge conflict? (When two branches change the same lines and Git cannot merge them automatically.)
