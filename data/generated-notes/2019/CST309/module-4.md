# M A N A G E M E N T O F Software Systems (CST309) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers managing software projects: risk, people, planning, pricing, scheduling and estimation, with COCOMO as the classic cost model. It then treats configuration and release management and the agile management frameworks SCRUM and Kanban.

## Software Project Management and Risk Management

Project management plans, monitors and controls a software project so that it meets its objectives.

- Activities: proposal writing, planning, estimating, scheduling, monitoring and reporting, risk management, people management.
- **Risk** is a probability-weighted threat. Risk identification, analysis (probability × impact), planning (avoid, mitigate, transfer, accept) and monitoring.
- Categories: technology, people, organisational, requirements, estimation risks.
- Tiny example: a risk register entry: "Key developer leaves (probability medium, impact high) → mitigation: pair programming and documentation."

## Managing People and Teamwork

- Motivating individuals: Maslow's hierarchy, Herzberg's motivators, clear goals and recognition.
- Teamwork: cohesion, communication, group composition and personality.
- Team structures: chief programmer team, matrix, agile self-organising teams.
- "People" factors often decide project outcomes more than tools.

## Project Planning, Software Pricing and Plan-driven Development

- **Planning:** scope, work breakdown, resources, schedule, risks, quality plan.
- **Software pricing:** cost plus, fixed price, effort-based, market-driven; pricing depends on estimates, risk and competition.
- **Plan-driven development:** detailed plan created before work; progress measured against it; suits stable requirements and regulated domains. Agile planning is incremental and re-planned each iteration.

## Project Scheduling and Agile Planning

- Scheduling assigns work to people and time: milestones, dependencies, Gantt charts, critical path.
- Tasks are identified from a work breakdown structure and estimated in person-days.
- Agile planning uses release planning, sprint planning, backlog prioritisation and velocity to forecast.

## Estimation Techniques and COCOMO

- **Estimation** can be expert-based, analogy-based, algorithm-based (COCOMO), or bottom-up/top-down.
- **COCOMO (Constructive Cost Model):** effort in person-months, E = a·(KLOC)^b × EAF, where the nominal constants for organic, semi-detached and embedded modes differ:
  - Organic: E = 2.4 (KLOC)^1.05, D = 2.5 E^0.38.
  - Semi-detached: E = 3.0 (KLOC)^1.12, D = 2.5 E^0.35.
  - Embedded: E = 3.6 (KLOC)^1.20, D = 2.5 E^0.32.
- Cost drivers (product, hardware, personnel, project attributes) adjust effort via the effort adjustment factor.
- Tiny example: 20 KLOC organic → E = 2.4 × 20^1.05 ≈ 2.4 × 23.1 ≈ 55 person-months.

**Exam tip:** state the mode, substitute values, and show the intermediate arithmetic; remember effort grows superlinearly with size.

## Configuration Management

Managing the evolution of a system's components.

- Identification of configuration items, version control, baseline management, change control, configuration auditing.
- **Version management:** track versions and variants; merging and branching (Git, SVN).
- **System building:** compiling, linking and building a complete executable from components; build scripts and CI.
- **Change management:** change request → impact analysis → approval → implementation → re-baseline.
- **Release management:** deciding what goes into a release, packaging, documentation and deployment.

## Agile Software Management: SCRUM and Kanban

- **SCRUM:**
  - Roles: product owner, Scrum master, development team.
  - Artefacts: product backlog, sprint backlog, increment.
  - Events: sprint planning, daily scrum, sprint review, sprint retrospective.
  - Sprints are fixed time boxes (typically two to four weeks).
- **Kanban and lean approaches:** visualise the workflow on a board, limit work in progress (WIP), manage flow, make policies explicit, improve continuously; no fixed iterations required.
- Lean emphasises eliminating waste, fast feedback and pulling work when capacity is available.

## Quick self-check

1. What are the SCRUM roles? Product owner, Scrum master, development team.
2. What does a WIP limit achieve in Kanban? It exposes bottlenecks and controls flow.
3. What is the COCOMO formula for organic mode? E = 2.4 (KLOC)^1.05 person-months.
