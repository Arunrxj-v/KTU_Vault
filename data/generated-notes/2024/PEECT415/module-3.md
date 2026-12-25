# Digital Systems and VLSI Design (PEECT415) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers hazards and practical timing issues in digital systems, then fault modelling and testing. It explains static and dynamic hazards, essential hazards, hazard-free design, synchronisers and debouncers, clock skew and jitter. It then develops fault-table, path-sensitisation and Boolean-difference methods, the Kohavi algorithm, automatic test pattern generation and built-in self-test.

## Hazards in combinational networks
A hazard is a momentary unwanted output caused by unequal path delays when one input changes.

- Static-1 hazard: output should stay 1 but glitches to 0 (two product terms adjacent in a K-map).
- Static-0 hazard: output should stay 0 but glitches to 1 (posed by adjacent sum terms).
- Dynamic hazard: output changes more than once when it should change once (typically in multi-level circuits).

**Exam tip:** In a 2-level SOP circuit, add a redundant cover term (consensus) to remove the static-1 hazard - show it on the K-map.

## Essential hazards and hazard-free design

- Essential hazard: arises from unequal delays along the feedback path in an asynchronous circuit; it cannot be removed by adding redundant terms.
- Remedies: add delay elements to match paths, or make the circuit insensitive to the order of changes by careful state assignment.
- Hazard-free design guidelines: avoid multi-level networks where possible, ensure each transition has a single path, include all adjacent covers, and check the network against each single input change.

**Exam tip:** Distinguish static vs dynamic vs essential hazards in one line each - a common short-answer question.

## Practical issues
- Data synchronisers: a chain of two or more flip-flops reduces metastability probability when sampling an asynchronous input.
- Mixed operating mode asynchronous circuits combine synchronous and asynchronous parts.
- Clock skew: different clock arrival times at flip-flops, shrinking timing margin; clock jitter: cycle-to-cycle period variation.
- Synchronous inputs change relative to the clock; asynchronous inputs can change at any time and must be synchronised.
- Flip-flops (D, JK, T) store state; simple applications include registers, counters and dividers.
- Switch debouncer: removes mechanical contact bounce using an RC filter, Schmitt trigger, or SR latch.

**Exam tip:** Explain metastability and how a two-flop synchroniser reduces its MTBF impact.

## Faults and fault table method
- Fault models: stuck-at-0/1, bridging, open, delay faults. The single stuck-at fault model is the standard abstraction.
- A fault table lists faults × test patterns with the outputs produced; faults with identical columns are indistinguishable (equivalent).
- Test generation: choose input vectors that produce different outputs for faulty and fault-free circuits.

**Exam tip:** Compute the fault-detection table for a 2-input gate circuit - a typical exam exercise.

## Path sensitisation and Boolean difference
- Path sensitisation: propagate the effect of a fault to an observable output by activating the fault (setting the line) and sensitising a path (setting side inputs appropriately). If a conflict arises, the fault is untestable along that path.
- Boolean difference: ∂f/∂x = f(x = 1) ⊕ f(x = 0); a test exists when this is 1 for some input combination, which gives the condition for detecting a fault at x.

**Exam tip:** Both methods usually give the same test set.

## Kohavi algorithm, ATPG and BIST
- Kohavi's algorithm uses a structured approach (fault table and cubes) to derive a minimal test set for combinational circuits.
- ATPG (automatic test pattern generation): algorithmic generation of tests, e.g. the D-algorithm (D = good 1/faulty 0), PODEM, FAN.
- Built-in self-test (BIST): test-pattern generator (LFSR) + circuit under test + output response analyser (signature register) on-chip, giving testability without external equipment.

**Exam tip:** Sketch a BIST architecture with LFSR and MISR and explain each block.

## Quick self-check
1. What causes a static-1 hazard? One-line: Two adjacent 1-covering product terms with unequal path delays when an input changes.
2. What is a stuck-at fault? One-line: A line permanently fixed at logic 0 or 1.
3. What is the role of an LFSR in BIST? One-line: It generates pseudo-random test patterns (and can compress responses as a signature analyser).
