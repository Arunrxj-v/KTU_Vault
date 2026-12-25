# Digital Electronics and Logic Design (EE204) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers sequential logic: latches and flip-flops, timing considerations, sequential storage circuits (toggle flip-flop clock divider, ripple counter, shift register), finite state machines (FSM) with design examples and counters, and Verilog procedural modelling with testbenches.

## Latches and flip-flops
- SR latch (NOR or NAND): S sets, R resets; invalid state for both active inputs in the NAND version (S=R=1 gives both outputs 1).
- SR latch with enable: adds an enable input, gating set/reset.
- JK flip-flop: like SR but resolves the invalid state as toggle (J=K=1).
- D flip-flop: output follows D at the clock edge; the workhorse of synchronous design.
- Register enabled flip-flop: D with an enable, holding value when disabled.
- Resettable flip-flop: asynchronous or synchronous reset to a known state.

**Exam tip:** Latches are level-sensitive; flip-flops are edge-sensitive. Prefer flip-flops for predictable timing.

## Sequential logic timing
- Setup time t_su: data must be stable before the clock edge.
- Hold time t_h: data must remain stable after the edge.
- Clock-to-Q delay t_cq, propagation delay t_pd, and maximum clock frequency from the critical path: T ≥ t_cq + t_pd,comb + t_su.
- Metastability: when setup/hold are violated, the output may be undefined for a time; resolved with synchronisers.
- Clock skew reduces timing margin.

## Common sequential circuits
- Toggle flip-flop: T input; Q toggles each clock. A chain divides the clock by 2^n.
- Asynchronous ripple counter: each flip-flop clocks the next, so the output bits are delayed (ripple); simple but slow.
- Shift register: serial-in/serial-out, parallel-in/parallel-out, used for serialisation and delay.

## Finite state machines
An FSM has states, inputs, outputs, and transition logic. Mealy outputs depend on state and input; Moore outputs depend only on state.

Design process: state diagram → state table → state assignment (encoding) → next-state and output logic → implementation with flip-flops and combinational logic (synthesis).

Example: a sequence detector for "11" or a traffic-light controller. Synchronous sequential circuits such as counters (mod-N, Johnson, ring) are FSMs with a simple structure.

**Exam tip:** Check for unused states and ensure the FSM self-recovers (or specify the reset state).

## Verilog (Part 2)
- Procedural assignment: `initial` (testbenches only, not synthesizable) and `always` blocks; blocking `=` vs non-blocking `<=` (use non-blocking for sequential logic).
- Conditional constructs: if/else, case statements.
- Test benches: apply stimulus to a device under test (DUT), observe outputs with `$monitor`/`$display`, include `$finish`.
- Modelling a D flip-flop:
```verilog
always @(posedge clk or posedge rst)
  if (rst) q <= 0; else q <= d;
```
- Modelling an FSM: two or three `always` blocks (state register, next-state logic, output logic), often with `case`.

**Exam tip:** Non-blocking assignments model the simultaneous update of flip-flops; mixing blocking and non-blocking incorrectly causes simulation races.

## Quick self-check
1. Setup vs hold time? Data must be stable before (setup) and after (hold) the clock edge.
2. Mealy vs Moore outputs? Mealy depends on state and input; Moore only on state.
3. Why use non-blocking assignments in sequential logic? To model simultaneous register updates and avoid races.
