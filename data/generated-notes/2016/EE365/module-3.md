# Digital System Design (EE365) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the practical problems of digital design: hazards in combinational networks, synchronisation of asynchronous inputs, clocking issues, and fault detection in combinational circuits using the fault table, path sensitisation and Boolean difference methods.

## Hazards - static and dynamic
A hazard is an unwanted transient pulse caused by unequal path delays in combinational logic.
- Static-1 hazard: output should stay 1 but momentarily glitches to 0.
- Static-0 hazard: output should stay 0 but momentarily glitches to 1.
- Dynamic hazard: output changes several times when it should change once (seen in multi-level circuits).
Detection on a K-map: static-1 hazards occur between adjacent 1-cells not covered by a common implicant; a static-0 hazard is the dual for 0-cells.
Elimination: add redundant cover terms (consensus terms) bridging adjacent cells, or implement in two-level SOP/POS form.

**Exam tip:** To remove a static-1 hazard, add the consensus term XY when the pair XZ′ and X′Y are present.

## Essential hazards and hazard-free design
An essential hazard arises in asynchronous sequential circuits from a change in input that must propagate to the state variable before it reaches the output logic; it cannot be removed by adding redundant gates, only by delaying the input or using proper state assignment.
- Design hazard-free circuits by keeping transitions race-free, adding redundant covers, and inserting delay elements where needed.
- Fundamental-mode assumptions (single input change, adequate settling time) must be respected.

## Data synchronizers and clocking issues
Asynchronous inputs can violate setup/hold times, causing metastability in flip-flops.
- A synchroniser (two cascaded flip-flops) reduces the probability of metastability reaching the logic; MTBF depends on clock frequency, data rate and the flip-flop's resolution time constant.
- Mixed-mode asynchronous circuits combine synchronous and asynchronous sections; handshake protocols manage the boundary.
- Clock skew: difference in clock arrival time between registers - reduces timing margin.
- Clock jitter: cycle-to-cycle variation of the clock edge - also eats into the timing budget.
- Synchronous inputs are referenced to the clock; asynchronous inputs may change at any time and need synchronisation.

**Exam tip:** Explain metastability in terms of setup/hold violation and how the second flip-flop gives the first a full clock period to resolve.

## Faults in digital circuits
Stuck-at faults (line stuck at 0 or 1) are the standard fault model.
- Fault table method: list circuits/tests in a table and mark which faults each test detects; choose a minimal test set covering all faults.
- Path sensitisation: propagate a fault effect along a path to an observable output by setting side inputs to the sensitising values (e.g., D-algorithm uses D and D̄).
- Boolean difference: the fault on line x is detected by the output equation F; the test condition is F_x ⊕ F_x′ = 1, i.e., dF/dx = 1. It gives all test vectors analytically.
Tiny example: F = A·B, line A stuck-at-0 is detected by B = 1, since dF/dA = B.

**Exam tip:** Path sensitisation needs both activation of the fault and propagation to the output - state both steps explicitly.

## Quick self-check
1. How is a static-1 hazard eliminated on a K-map? - By adding a redundant implicant covering the adjacent 1-cells.
2. What is clock skew? - The difference in arrival times of the clock at different registers.
3. What does the Boolean difference dF/dx = 1 mean? - A change on line x propagates to output F, so it gives the test condition for a fault on x.
