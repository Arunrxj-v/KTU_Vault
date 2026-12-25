# Introduction To Software Testing (CST382) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats testing as a managed engineering activity: planning, organizing people, designing and tracking test assets, handling defects, measuring quality and managing risk. It introduces the standard documents that make testing repeatable and auditable.

## Test Organization and Roles
- **Test manager/lead:** plans, estimates, tracks progress and reports.
- **Test designers/analysts:** derive conditions and design cases.
- **Testers:** execute, compare, log defects and retest.
- **Developers:** unit tests, fixes and support.
- **Independent test team:** separation from developers reduces bias; independence ranges from tester-authoring-unit-tests to a separate external organization.
Testers need domain knowledge, curiosity, attention to detail and a constructive, non-blaming attitude.

## Test Planning
The test plan (IEEE 829 style) records:
- scope, objectives and items to be tested;
- approach and strategy, including the levels and techniques;
- entry and exit criteria;
- resources, roles, schedule and effort estimates;
- environment and data requirements;
- risks and contingencies;
- deliverables and metrics.
**Entry criteria** define when testing may start (code builds, smoke test passes); **exit criteria** define when it may stop (coverage reached, no open critical defects, defect-discovery rate below threshold). Test estimation uses experience, historical data, function points or test case counts.

## Test Strategy and Test Case Design
A test strategy is the high-level choice of how quality is assured: analytical (risk-based), model-based, methodical (checklists, taxonomies), heuristic, consultative or regression-averse. Test design specifications turn requirements into test conditions, test cases and expected results, each with preconditions, input data, steps and postconditions. Traceability links requirements -> test cases -> defects and shows what is untested.

## Defect Management
A defect report contains id, title, environment, build, steps to reproduce, expected vs actual, severity, priority, attachments and status. **Severity** is the impact on the system; **priority** is the urgency of fixing - they are independent (a crash in a rarely used screen may be high severity, low priority).
A typical defect life cycle: `New -> Assigned -> Open -> Fixed -> Retest -> Closed`, with branches `Rejected`, `Deferred`, `Duplicate`, `Reopened`. Defect triage meetings decide priority and assignment.

## Test Metrics and Monitoring
Useful metrics include:
- test case execution progress and pass/fail rates;
- defect density (defects per module or KLOC), defect discovery and closure rates;
- test coverage (requirements, code, risk);
- mean time to detect, fix and retest;
- escaped defects found after release.
Metrics should guide decisions, not reward numbers; Goodhart's law warns that measures become targets and lose meaning.

## Risk-Based Testing
Risk `= likelihood x impact`. For each requirement or feature, assess the probability of failure and the damage it would cause, then allocate testing effort proportionally. High-risk areas get deeper techniques, more levels and earlier attention. Risk analysis also drives prioritization when time is limited and informs exit decisions.

## Configuration Management
Testware is configuration-managed: versions of test cases, scripts, data, environments and builds must be identifiable so that a result can be reproduced. A build is promoted through environments (dev -> test -> staging -> production) only after smoke tests pass.

## Quick self-check
1. *How do severity and priority differ?* - Severity is the technical impact of a defect; priority is how urgently it should be fixed.
2. *What are entry and exit criteria?* - Conditions that must hold to start testing and to declare it complete.
3. *How is risk used in testing?* - Effort is allocated by risk (likelihood x impact), so high-risk areas get deeper and earlier testing.
