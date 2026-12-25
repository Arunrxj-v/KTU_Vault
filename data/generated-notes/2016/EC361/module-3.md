# Digital System Design (EC361) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers hazards in combinational networks (static, dynamic, essential), hazard-free design, synchronizers and practical timing issues (clock skew and jitter), and fault detection methods: fault table, path sensitization and Boolean difference.

## Hazards in combinational networks
- A **hazard** is a momentary false output caused by unequal path delays when one input changes.
- **Static-1 hazard:** output should stay 1 but glitches to 0; seen when two adjacent 1-cells in the K-map are not covered by a common prime implicant.
- **Static-0 hazard:** output should stay 0 but glitches to 1 (POS implementation).
- **Dynamic hazard:** output should change once but changes two or more times - occurs in multi-level circuits.
- Detection: K-map adjacent cells, or test with a single input change.
- **Exam tip:** the fix for static-1 is to add the consensus term (the prime implicant covering the adjacent pair).

## Essential hazards and hazard-free design
- **Essential hazard:** exists even in a single delay model; caused by a change in an input variable reaching a feedback path before the state change - characteristic of asynchronous circuits.
- Elimination: add delays in the feedback path, or slow the input change.
- Hazard-free design: cover all adjacent 1s with common implicants (static-1), use a POS with all adjacent 0s covered (static-0), avoid multilevel logic where possible.
- **Exam tip:** draw the timing diagram before and after the fix - marks are given for showing the glitch.

## Data synchronizers
- When an asynchronous input enters a synchronous system, it may violate setup/hold, causing **metastability**.
- A two-flip-flop synchronizer (plus a delay) reduces the probability of metastability propagating; MTBF grows exponentially with the settling time.
- Data synchronizers handle multi-bit buses: use handshake or FIFO schemes rather than synchronizing each bit independently.

## Mixed operating mode and practical issues
- **Mixed-mode:** parts of a circuit are synchronous, parts asynchronous (e.g. a synchronous core with an asynchronous interface).
- **Clock skew:** spatial difference in clock arrival time; it reduces the effective setup/hold margins.
- **Clock jitter:** temporal variation of the clock period; it also eats timing margin.
- **Synchronous inputs** must meet setup/hold; **asynchronous inputs** need synchronizers or handshaking.
- **Exam tip:** define skew vs jitter clearly - skew is space, jitter is time.

## Faults: fault table method
- Fault models: **stuck-at-0** and **stuck-at-1** at each line, bridging, and delay faults.
- **Fault table method:** list all faults (rows) against all test vectors (columns); mark detected faults. Choose the minimal set of tests covering all faults.
- Fault equivalence merges faults with identical behaviour; fault collapsing reduces the table.

## Path sensitization method
- To test a line for a stuck-at fault, set up:
  1. **Activate** the fault (drive the line to the opposite value).
  2. **Propagate** it to a primary output (sensitized path).
  3. **Justify** the required inputs.
- Use Boolean difference or D-calculus (D = good 1/faulty 0) to trace the path.
- **Exam tip:** write the path as `D` symbols through gates - the primitive D-cubes (D→0 at AND, etc.) make it mechanical.

## Boolean difference method
- `dF/dx = F(x=1) ⊕ F(x=0)`; if it equals 1 for a test vector, then x is sensitized to the output F and the vector detects x stuck-at faults.
- Test for x s-a-0: choose vector with `x = 1` and `dF/dx = 1`; for s-a-1: `x = 0` and `dF/dx = 1`.
- It generalizes path sensitization algebraically.

## Quick self-check
1. How do you remove a static-1 hazard? - Add the consensus prime implicant covering the adjacent 1 pair.
2. What causes metastability? - A flip-flop input violating setup/hold during an asynchronous transition.
3. What is the Boolean difference of F with respect to x? - `F(x=1) ⊕ F(x=0)`.
