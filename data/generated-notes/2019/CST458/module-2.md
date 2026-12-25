# Software Testing (CST458) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Graph-based testing models a program or specification as nodes and edges, then defines coverage criteria over paths. This module covers tours, control-flow graphs, and coverage criteria.

## Graphs and tours
A graph has nodes (vertices) and edges. A path is a sequence of nodes connected by edges.

- **Tour:** a test path tours a subpath if the subpath appears as a contiguous sequence within it.
- **Tour with side trips:** the subpath appears with extra detours that leave and return to nodes on the subpath.
- **Tour with detours:** the subpath's nodes appear in order, but not necessarily contiguously.

**Past KTU question:** Define Tour, Tour with side trips, and Tour with detours.

**Exam tip:** Distinguish side trips (leave a node and return to a later node on the path) from detours (leave and rejoin at a different point).

## Control flow graphs
A control flow graph (CFG) has one node per statement or basic block and edges for possible control transfer.

Example:
```
if (m < 0) { ... }
else if (y <= 10) { ... }
else { ... }
z = w + x;
```
The CFG has a decision node for the first `if`, a branch node for the `else if`, statement nodes for each body, and a join node before `z = w + x`.

**Past KTU question:** Draw the control flow graph for the given code fragment.

## Coverage criteria
For a set of test requirements TR derived from the graph:

- **Node coverage (NC):** TR = all reachable nodes.
- **Edge coverage (EC):** TR = all reachable edges (subsumes node coverage).
- **Edge-pair coverage:** all paths of length up to 2.
- **Prime path coverage (PPC):** all simple paths that are not proper subpaths of another simple path; strongest, but can be infeasible.

A test set is adequate for a criterion if every requirement is toured by some test path.

**Past KTU question:** For a given graph, list test requirements for node coverage, edge coverage, and prime path coverage.

## Path selection and infeasibility
Not every graph path is executable (infeasible path). Criteria based on all paths can demand impossible tests, so practical strategies choose a subset:

- Random path selection
- Round-trip path selection (cycles)
- Basis path testing (independent paths from cyclomatic complexity V(G) = E - N + 2)

**Past KTU question:** List and explain any three path selection coverage criteria.

## Quick self-check
1. Which criterion subsumes node coverage? - Edge coverage.
2. What is an infeasible path? - A path in the graph with no corresponding executable input.
3. What is cyclomatic complexity? - E - N + 2, the number of independent paths.
