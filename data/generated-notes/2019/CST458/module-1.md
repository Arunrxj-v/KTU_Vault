# Software Testing (CST458) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Software testing evaluates a product to find defects and provide confidence in its quality. This module defines the central vocabulary, distinguishes verification from validation, and covers reviews and static techniques.

## Failure, error, fault, and defect
- **Error (mistake):** a human action that produces an incorrect result.
- **Fault/defect/bug:** the incorrect artefact in code or documentation (the manifestation of an error).
- **Failure:** the observable deviation from expected behaviour when the fault executes.
- **Defect** is often used synonymously with fault in industry literature.

The causal chain is: error → fault → (execution) → failure.

**Past KTU question:** Define the terms failure, error, fault, and defect in software testing literature.

**Exam tip:** Give the chain with one concrete example: a programmer writes `x = y - 1` instead of `y + 1` (error), the code holds the wrong operator (fault), and running it yields a wrong total (failure).

## Verification vs validation
- **Verification:** "Are we building the product right?" - conformance to specification and design (reviews, inspections, static analysis).
- **Validation:** "Are we building the right product?" - meeting user needs (dynamic testing, acceptance testing).

**Past KTU question:** Differentiate between validation and verification.

## Defect prevention
Defect prevention stops defects before they are injected.

- Root-cause analysis of past defects
- Standards, checklists, and coding guidelines
- Training and process improvement
- Early reviews and static analysis
- Measuring defect trends and feeding lessons back

**Past KTU question:** Write a short note on defect prevention.

## Reviews and the review team
A formal review examines work products by people rather than by execution.

Roles:
- **Moderator:** plans and leads the review, keeps it focused, ensures follow-up.
- **Presenter/author:** explains the product and answers questions.
- **Reviewer/inspector:** examines the artefact and raises defects.
- **Recorder/scribe:** logs issues and decisions.

**Past KTU question:** Describe the roles of presenter and moderator in a review team.

## Code review process
1. Planning: select code, reviewers, checklist.
2. Preparation: individuals read and annotate.
3. Review meeting: discuss and classify issues (defect, style, question).
4. Rework: the author fixes issues.
5. Follow-up: verify fixes and close.

Reviews find defects early and cheaply, and also spread knowledge.

**Past KTU question:** With the help of a diagram, explain the steps in the code review process.

## Quick self-check
1. Which term denotes observable wrong behaviour? - Failure.
2. Is inspection verification or validation? - Verification.
3. What is the moderator's main duty? - Leading the review and ensuring follow-up.
