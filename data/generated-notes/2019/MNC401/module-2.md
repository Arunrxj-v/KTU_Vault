# Industrial Safety Engineering (MNC401) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the tools used to find hazards before they cause accidents and to rank the resulting risks. It moves from qualitative checklists to structured studies such as HAZOP and FMEA, and ends with the risk matrix that decides what must be fixed first.

## Hazard identification techniques
- **Checklist and what-if analysis:** compare the plant against standards or ask "what if?" questions - fast, but limited by the team's imagination.
- **Preliminary hazard analysis (PHA):** at the design stage, list hazards, causes, consequences and initial risk for each sub-system.
- **HAZID:** a team-based structured brainstorm of hazards using guide words and the process flow.
- **HAZOP (Hazard and Operability study):** a systematic study of a process using a node-by-node approach, applying **guide words** - No/None, More, Less, As well as, Part of, Reverse, Other than - to process parameters (flow, temperature, pressure, level). Each deviation is examined for causes, consequences and safeguards. It is the standard method for chemical and process plants.
- **FMEA (Failure Mode and Effect Analysis):** for each component, list failure modes, their effects, and rate **severity (S), occurrence (O) and detection (D)**; the **RPN = S × O × D** ranks priorities. FMECA adds criticality.
- **Fault tree analysis (FTA):** deductive, top-down logic diagram starting from a top event and combining basic causes with AND/OR gates; can compute probability from basic event data.
- **Event tree analysis (ETA):** inductive, forward from an initiating event through success/failure branches of safeguards.

## Risk assessment
- Steps: **identify** hazards → **analyse** who can be harmed and how → **evaluate** risk against criteria → **control** → **record and review**.
- A **risk matrix** combines likelihood and severity into levels (e.g., 5×5 matrix: low, medium, high, extreme), each with an action requirement: extreme - stop immediately; high - action soon; medium - monitor.
- **LOPA (Layer of Protection Analysis):** semi-quantitative; starting from an initiating event frequency, each independent protection layer (IPL) reduces the frequency; compare to the tolerable risk target to decide whether additional safeguards are needed.
- **ALARP:** reduce risk until the cost of further reduction is grossly disproportionate to the benefit.

## Hazard control and monitoring
- Apply the hierarchy of controls: eliminate, substitute, engineer, administer, PPE.
- **Safety instrumented systems (SIS)** with safety integrity levels (SIL) provide automatic shutdown when a process deviates.
- Review risk assessments when the process, material or workforce changes - not only once at commissioning.

**Exam tip:** For a HAZOP question, state the node, parameter, guide word, deviation, cause, consequence and safeguard in a table - this structure recovers most marks.

## Quick self-check
1. **What are HAZOP guide words used for?** - To systematically generate deviations of process parameters in each node, e.g. "No flow", "More pressure".
2. **How is RPN calculated in FMEA?** - RPN = Severity × Occurrence × Detection.
3. **What does ALARP mean?** - Risk should be reduced as low as reasonably practicable, balancing further reduction against cost.

