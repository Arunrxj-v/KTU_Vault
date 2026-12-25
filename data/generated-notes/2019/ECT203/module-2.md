# LOGIC CIRCUIT DESIGN (ECT203) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Combinational circuits produce outputs that depend only on the present inputs. This module covers arithmetic blocks, code converters, multiplexers and their use in logic design, plus a first look at Verilog HDL.

## Adders, subtractors and comparators
- Half adder: S = A ⊕ B, C = AB. Full adder: S = A ⊕ B ⊕ C_in, C_out = AB + C_in(A ⊕ B).
- Subtractor: A − B with borrow; 2's complement uses a full adder with B inverted and C_in = 1.
- Ripple-carry adder: n full adders chained; delay grows with n. Carry look-ahead adder computes carries in advance: C_{i+1} = G_i + P_i C_i with G_i = A_i B_i and P_i = A_i ⊕ B_i → faster at the cost of more logic.
- BCD adder: 4-bit binary adder plus a correction stage (+6 when the sum exceeds 9 or a carry occurs).
- Comparator: equality via XNOR; magnitude decided from the most significant bit down.

## Decoders, encoders and code converters
- Decoder n-to-2ⁿ: each output is one minterm; for 2-to-4: Y0 = Ā B̄, Y1 = ĀB, Y2 = AB̄, Y3 = AB.
- Encoder 2ⁿ-to-n: the reverse operation; a priority encoder handles simultaneous inputs.
- Code converters: binary↔BCD, binary↔Gray (G = B ⊕ (B >> 1)), Excess-3 and 7-segment.
- Parity generator: the XOR of all bits gives odd or even parity.

## Multiplexers, demultiplexers and MUX implementation
- A 2ⁿ:1 MUX selects one of many inputs using n select lines; a DEMUX routes one input to one of many outputs.
- Boolean implementation: a 2ⁿ:1 MUX with n select lines implements any n-variable function by tying each data input to 0 or 1. With n−1 select lines, the remaining variable enters each data input as 0, 1, x or x̄.
- Example: F(A,B) = Σ(1,2) = A'B + AB' implemented with a 2:1 MUX using A as select: D0 = B, D1 = B̄.

## Introduction to Verilog HDL
- Module structure: `module name (ports); ... endmodule`, with port directions input/output/inout.
- Basic elements: `wire`, `reg`, parameters; `assign` for continuous (dataflow) assignments; `always @(*)` for combinational blocks.
- Operators: bitwise (&, |, ^, ~), logical, relational, shift, concatenation {} and replication {n{}}.
- Example:
  `module and_gate(input a, input b, output y); assign y = a & b; endmodule`
- A testbench instantiates the design, drives the inputs and observes the outputs (for example with $monitor).
**Exam tip:** know when to use blocking (=) versus non-blocking (<=) assignments, and be ready to implement a given Boolean function with a MUX.

## Quick self-check
1. Contrast ripple-carry and carry look-ahead adders. - Ripple-carry propagates the carry through each stage (delay ∝ n); CLA computes carries in parallel from generate/propagate signals (faster, more hardware).
2. How many select lines does an 8:1 multiplexer need? - Three.
3. How is Gray code obtained from binary? - G_i = B_i ⊕ B_{i+1}, i.e. each Gray bit is the XOR of adjacent binary bits.
