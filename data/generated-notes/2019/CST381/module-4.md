# Concepts In Software Engineering (CST381) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module is about managing software projects: risk, people and teamwork, planning and scheduling, cost estimation (including COCOMO), configuration and release management, and agile management frameworks such as SCRUM and Kanban.

## Risk Management
Risk management identifies, assesses and controls risks that could affect cost, schedule, quality or safety.
- Process: risk identification → risk analysis (probability × impact) → risk planning (avoid, mitigate, transfer, accept) → risk monitoring.
- Common categories: technology, people, requirements, estimation, tools, and organizational risks.
- A **risk exposure** value = probability × loss; use it to prioritize.
- **Exam tip:** Present risks in a table with probability, impact, and a concrete mitigation plan.

## Managing People and Teamwork
- Motivations matter: staff are motivated by recognition, growth, fair pay and good working conditions (Maslow, Herzberg theory is often cited).
- Team structures: hierarchical (chief programmer), democratic/self-organizing, and mixed.
- Team cohesion, communication, and personality handling (e.g. conflict) affect productivity; agile teams emphasize self-organization and cross-functionality.
- **Exam tip:** Distinguish "managing people" (motivation, environment) from "managing the project" (plan, schedule, cost).

## Project Planning
- **Software pricing:** cost-plus vs market-driven pricing; factors - effort, risk, contract type (fixed price vs time and materials), market conditions.
- **Plan-driven development:** heavy up-front planning, detailed milestones, documents.
- **Project scheduling:** WBS, activities and dependencies, Gantt charts, critical path, milestones.
- **Agile planning:** rolling-wave planning, iteration planning, backlog prioritization; release planning by story points.

## Estimation Techniques
- **Expert judgment** - fast, subjective.
- **Algorithmic cost models** - formula from size and cost drivers.
- **Machine learning / analogy** - from past project data.
- **Function points** - measure from user-visible functionality.
- **COCOMO cost modeling:** Constructive Cost Model. Basic formula Effort = a·(KLOC)^b person-months; COCOMO II uses scale and cost drivers (product, platform, personnel, project) as multipliers. Effort multipliers of the intermediate model refine the basic estimate, and schedule is derived from effort.
- **Exam tip:** State clearly that estimates are uncertain, and that algorithmic models must be calibrated to local data.

## Configuration Management
Managing the evolution of a system's components:
- **Version management:** repository of versions, branching, merging, tagging releases.
- **System building:** assembling components, libraries, and configuration data into a runnable system (build scripts, dependency management).
- **Change management:** change requests, impact analysis, approval, implementation and traceability.
- **Release management:** deciding what goes into a release, packaging, deployment and rollback plans.

## Agile Software Management
- **SCRUM framework:** roles (Product Owner, Scrum Master, Development Team); artifacts (product backlog, sprint backlog, increment); events (sprint planning, daily scrum, sprint review, retrospective). Sprints are fixed-length (typically 2-4 weeks) with a potentially shippable increment.
- **Kanban:** visualize work on a board with columns (To Do, Doing, Done), limit work-in-progress (WIP), measure cycle time, and pull work when capacity frees. Lean approaches emphasize eliminating waste, flow, and continuous improvement (kaizen).
- **Exam tip:** Contrast SCRUM (iterative time-boxes, defined roles/events) with Kanban (continuous flow, WIP limits, no mandatory iterations).

## Quick self-check
1. What does COCOMO estimate? - Effort (person-months), and from it cost and schedule.
2. Which configuration activity records why a change was approved? - Change management (change control).
3. SCRUM artifact listing all desired work? - The product backlog.
