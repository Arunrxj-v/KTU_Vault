# DIGITAL ELECTRONICS AND LOGIC DESIGN (GAEST305) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers sequential logic: latches and flip-flops, timing considerations, counters, shift registers and finite state machines. It closes with Verilog Part 2 - procedural assignment, conditional constructs, testbenches and modelling of D flip-flops and FSMs.

## Latches and flip-flops
- **SR latch:** cross-coupled NOR (or NAND) gates hold a state; the forbidden input combination is its limitation.
- **SR latch with enable:** a gated version that accepts inputs only when enabled.
- **JK flip-flop:** removes the forbidden state by toggling when J = K = 1; race-around requires edge triggering or a master-slave structure.
- **D flip-flop:** Q follows D at the clock edge - the workhorse of synchronous design.
- **Register-enabled and resettable flip-flops:** add enable and asynchronous or synchronous reset inputs.
**Exam tip:** Latch = level-sensitive; flip-flop = edge-triggered - this distinction drives every timing argument.

## Sequential logic timing considerations
- Setup time: data must be stable before the clock edge; hold time: stable after it.
- Propagation delay includes clock-to-output and combinational delay.
- Clock skew shifts the effective edge between registers and can cause hold violations.
- Metastability can occur when setup/hold are violated; synchronisers reduce its risk.
**Exam tip:** Maximum clock frequency is limited by the longest register-to-register path plus setup time and skew.

## Common circuits: toggle flop, ripple counter, shift register
- A toggle flip-flop divides the clock by 2.
- An asynchronous ripple counter chains toggle flip-flops; outputs are clean but intermediate states glitch (ripple).
- A shift register moves data one stage per clock, used for serial-to-parallel conversion, delays and sequences.
**Exam tip:** Ripple counters are simple but accumulate propagation delay - synchronous counters are faster and glitch-free.

## Finite state machines and synchronous counters
- FSM design process: state diagram → state table → state encoding → next-state and output logic → circuit.
- Moore machine: output depends on state only; Mealy machine: output depends on state and inputs.
- Logic synthesis for an FSM minimises the next-state and output functions from the encoded state table.
- Synchronous counters are FSMs with a simple next-state rule; design examples include sequence detectors and traffic controllers.
**Exam tip:** The state-encoding choice (binary, one-hot, Gray) changes the combinational logic size - mention the trade-off.

## Verilog Part 2
- Procedural assignment inside `always` blocks: blocking (`=`) executes in order, non-blocking (`<=`) schedules updates at the end of the time step.
- Conditional constructs: `if/else` and `case`.
- Testbenches apply stimulus, instantiate the design under test and check outputs - they are not synthesised.
- Modelling a D flip-flop: `always @(posedge clk) q <= d;`
- Modelling an FSM: two or three `always` blocks separating state register, next-state logic and output logic.
**Exam tip:** Use non-blocking assignments for sequential logic and blocking for combinational logic - mixing them causes simulation/synthesis mismatch.

## Quick self-check
1. What distinguishes a latch from a flip-flop? - A latch is level-sensitive; a flip-flop is edge-triggered.
2. What does a toggle flip-flop do to a clock? - It divides the frequency by 2.
3. Which assignment should sequential logic use in Verilog? - Non-blocking assignment (<=).
