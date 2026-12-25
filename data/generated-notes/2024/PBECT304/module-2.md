# LOGIC CIRCUIT DESIGN (PBECT304) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers standard combinational blocks - adders, subtractors, decoders, encoders, multiplexers and comparators - and how they combine into larger datapaths. It ends with an introduction to Verilog HDL.

## Half adder and full adder
- Half adder (2 bits): S = A⊕B, C = AB.
- Full adder (3 bits): S = A⊕B⊕Cᵢₙ, C_out = AB + Cᵢₙ(A⊕B); two half adders plus an OR gate make one.

**Exam tip:** Drawing a full adder from two half adders is a classic question - label intermediate sums and carries.

## Subtractors
- Half subtractor: D = A⊕B, borrow = A′B.
- Full subtractor: D = A⊕B⊕Bᵢₙ, B_out = A′B + A′Bᵢₙ + BBᵢₙ.
- Since A − B = A + B̄ + 1, XOR-controlled inverters turn an adder into an add/subtract unit.

## BCD adder
- Add BCD digits with a 4-bit adder; if the sum exceeds 9 or a carry appears, add 0110 (6).
- Correction condition: K + Z₃Z₂ + Z₃Z₁, where Z is the binary sum and K its carry.

## Ripple carry and carry look ahead adders
- Ripple carry chains full adders; simple, but delay grows linearly with n.
- CLA uses Gᵢ = AᵢBᵢ and Pᵢ = Aᵢ⊕Bᵢ, so Cᵢ₊₁ = Gᵢ + PᵢCᵢ, computing carries in parallel.

## Decoders
- An n-to-2ⁿ decoder activates exactly one output per input code; each output is a minterm.
- Enable inputs allow expansion; a decoder followed by OR gates implements any SOP expression.

## Encoders
- The inverse of a decoder: 2ⁿ inputs to n outputs.
- A priority encoder resolves simultaneous inputs by encoding the highest-priority index.

## Code converters
- Translate between codes: binary↔BCD, binary↔Gray, BCD-to-7-segment.
- Binary to Gray: Gᵢ = Bᵢ₊₁ ⊕ Bᵢ (MSB copied); Gray to binary: Bᵢ = Bᵢ₊₁ ⊕ Gᵢ.

## Comparators
- Compare two n-bit words, outputting A>B, A=B and A<B.
- Equality is the AND of per-bit XNORs; magnitude is decided from the MSB downward.

## Parity generator
- Even parity P = XOR of all data bits; odd parity is its complement.
- The receiver recomputes parity and flags a mismatch; it detects odd-count bit errors but cannot correct them.

## Multiplexers
- A 2ⁿ-to-1 MUX selects one input with n select lines: Y = Σ Dᵢ·mᵢ.
- 2-to-1: Y = S̄D₀ + SD₁; larger MUXes cascade 2-to-1 stages.

## De-multiplexers
- A 1-to-2ⁿ DEMUX routes one input to the selected output - the inverse of a MUX.
- A decoder with data on its enable input acts as a DEMUX.

## Implementation of Boolean algebra using MUX
- A 2ⁿ-to-1 MUX realises any n-variable function by tying each data input to 0 or 1 per the truth table.
- With n−1 select lines, the remaining variable feeds the data inputs as itself, its complement, 0 or 1.
- Example: f(A,B) = Σ(1,3) on a 4-to-1 MUX gives D₀=0, D₁=1, D₂=0, D₃=1.

## Introduction to Verilog HDL - basic language elements
- A module is the basic unit: module name(ports); ... endmodule.
- Types: wire (nets), reg (procedural), vectors like [3:0]; 4'b1010 is a 4-bit binary literal.
- assign is continuous assignment; always @(...) is procedural; operators include & | ^ ~ and && || !.

## Basic implementation of logic gates and combinational circuits
```verilog
module gates(input a, b, output y_and, y_or);
  assign y_and = a & b;
  assign y_or  = a | b;
endmodule
```
- Dataflow style uses assign; behavioural style uses always @(*) with if/case.
- Half adder: assign s = a ^ b; assign c = a & b;

## Quick self-check
1. How many 2-to-1 MUXes build a 4-to-1 MUX? - Three.
2. What is the BCD correction condition? - Sum > 9 or carry out: K + Z₃Z₂ + Z₃Z₁.
3. Which Verilog keyword denotes continuous assignment? - assign.
