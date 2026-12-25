# Design and Engineering (BE102) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module presents the engineering design process as an organised sequence of phases with feedback loops. It covers problem definition, conceptual design, embodiment and detail design, and the reviews that keep a project honest. It also introduces functional decomposition and common design methods.

## Why follow a process?
- It makes the work repeatable and auditable.
- It forces the team to agree on the problem before jumping to solutions.
- It provides checkpoints for review and decision making.
- It is not a straight line: it loops back constantly as knowledge improves.

## Phases of design (Pahl and Beitz)
1. **Task clarification** - collect requirements, constraints and specifications.
2. **Conceptual design** - abstract the problem, decompose functions, generate solution principles, evaluate and select.
3. **Embodiment design** - fix layout, form, materials and components; check function, ergonomics and production.
4. **Detail design** - dimensions, tolerances, drawings, parts lists, manufacturing instructions.
5. **Verification and documentation** - test, refine, record.

The cost of change rises sharply as the design matures, so errors are cheapest to fix early. The design is "frozen" progressively at each review.

## Problem definition
- Write a need statement, then a problem statement that is not solution-specific ("support a 500 N load" rather than "make a stronger bracket").
- Identify stakeholders and their requirements; quality function deployment (the "house of quality") maps customer needs to design features.
- Build an objectives tree: goals broken into sub-goals.
- Separate **constraints** (hard limits) from **criteria** (measures of quality).

## Functional decomposition
Treat the system as a **black box** with inputs (energy, material, information), outputs and disturbances. The overall function is split into sub-functions written as verb-noun pairs ("transmit torque", "detect temperature"). Alternative solution principles for each sub-function are found from literature, patents and existing products, then combined into a working structure.

## Design methods and tools
- **Morphological chart** - rows of sub-functions, columns of solution options; combinations give candidate concepts.
- **Decision matrix** - weighted criteria scored against alternatives; useful but sensitive to the scores chosen.
- **FMEA (failure mode and effects analysis)** - lists failure modes with severity, occurrence and detection to rank risk.
- **Design reviews** - stage gates where peers challenge assumptions.
- **Iteration** - prototype, test, learn, repeat.

## A short example
Designing a bicycle rack: functions include "support bicycle", "prevent theft" and "resist weather". Concepts might use a frame, clamps or hooks, in steel or aluminium. A decision matrix weighing cost, strength, weight and installation effort selects among them, after which the chosen concept is detailed.

## Quick self-check
1. **List the four main phases of the Pahl-Beitz model.** Task clarification, conceptual design, embodiment design and detail design (with verification and documentation).
2. **What is the difference between a constraint and a criterion?** A constraint is a limit that must be met; a criterion is a quality measure used to compare solutions.
3. **What is functional decomposition?** Breaking the overall function into sub-functions so alternative solution principles can be found and combined.
