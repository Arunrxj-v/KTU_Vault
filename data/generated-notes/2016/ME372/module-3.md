# Operations Research (ME372) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
Sequencing and network analysis deal with the order and timing of operations. This module covers job sequencing on two, three and m machines, network construction and time analysis, CPM and PERT, and project crashing.

## Sequencing problems
- Jobs must be processed on machines in a fixed order; the order of jobs is to be decided.
- Objectives: minimise the total elapsed time (makespan), idle time or mean flow time.
- Assumptions: each job visits each machine once, in the same order, without pre-emption, and processing times are known.

## Problems with n jobs through 2, 3 and m machines
- Two machines: Johnson's rule. List the smallest processing time; if it is on the first machine, schedule the job first, otherwise schedule it last; repeat.
- Three machines: reduce to a two-machine problem when min t1 ≥ max t2 or min t3 ≥ max t2, using t1' = t1 + t2 and t2' = t2 + t3, then apply Johnson's rule.
- m machines: no simple exact rule in general; use heuristics, simulation or assignment-based methods.

## Network analysis: basic terms and construction
- Activity is represented by an arrow, an event by a node; a dummy activity shows logical dependence only.
- Terms: path, critical path, float (slack), earliest and latest event times.
- Construction rules: no two activities may share the same start and end events (use a dummy), no loops, and a single start and end event.

## CPM and PERT
- CPM (deterministic): compute early start/early finish (forward pass) and late start/late finish (backward pass).
- Total float = LS − ES = LF − EF; the critical path has zero float and is the longest path.
- PERT (probabilistic): expected time te = (a + 4m + b)/6 and variance σ² = ((b − a)/6)².
- Probability of completing by time T: z = (T − Te)/σ, then use the normal table.
**Exam tip:** Draw the network, tabulate ES, EF, LS, LF and float, then identify the critical path; this earns most of the marks.

## Cost considerations in network analysis: crashing
- Crashing shortens activity duration at an extra cost; only critical activities can reduce the project duration.
- Cost slope = (crash cost − normal cost)/(normal time − crash time).
- Crash the critical activity with the lowest cost slope first, re-check the critical path, and stop when the crash cost exceeds the delay penalty or all paths become critical.
**Exam tip:** Watch for a new critical path appearing after each crash, which limits further reduction.

## Quick self-check
1. State Johnson's rule. → Sequence the shortest-time job first if its time is on the first machine, otherwise last; repeat.
2. What is total float? → LS − ES = LF − EF, the spare time available to an activity.
3. Give the PERT expected-time formula. → te = (a + 4m + b)/6.
