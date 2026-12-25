# Digital Electronics and Logic Design (EE204) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers medium-scale integration (MSI) logic blocks (decoders, encoders, multiplexers, demultiplexers), digital building blocks (adders, subtractors, comparators), and structural design in Verilog with hierarchy, gate primitives, user-defined primitives, and delays.

## MSI logic
- Decoder: n inputs → 2^n outputs, exactly one active. Examples: binary decoder, one-hot decoder, 7-segment display decoder (BCD to segments a–g, usually active-low with common anode).
- Encoder: 2^n inputs → n outputs; an octal-to-binary encoder; priority encoders resolve multiple active inputs.
- Multiplexer (MUX): 2^n data inputs → 1 output selected by n select lines; y = Σ m_i d_i. Used as a universal logic element and for data routing.
- Demultiplexer: 1 input → 2^n outputs, the inverse of a MUX.

**Exam tip:** Any Boolean function can be implemented with a 2^n:1 MUX by tying data inputs to 0 or 1.

## Arithmetic circuits
- Half adder: A, B → S = A ⊕ B, C = AB.
- Full adder: A, B, C_in → S = A ⊕ B ⊕ C_in; C_out = AB + C_in(A ⊕ B). Can be built from two half adders plus an OR.
- Half subtractor: D = A ⊕ B, borrow = A′B.
- Full subtractor: D = A ⊕ B ⊕ B_in; B_out = A′B + A′B_in + B B_in.
- Ripple-carry adder: cascade full adders; carry propagation delay limits speed. Carry-lookahead reduces it.
- Comparator: compares two n-bit words, producing A>B, A=B, A<B; A=B is the AND of XNORs while greater/less use the most significant differing bit.

**Exam tip:** A full adder can also be made with a 3:8 decoder plus OR gates for the minterms 1,2,4,7 (sum) and 3,5,6,7 (carry).

## Structural design and hierarchy
Structural modelling instantiates lower-level modules:
```verilog
module full_adder(input a, b, cin, output s, cout);
  wire s1, c1, c2;
  half_adder ha1(a, b, s1, c1);
  half_adder ha2(s1, cin, s, c2);
  assign cout = c1 | c2;
endmodule
```
- Hierarchy: a top module contains child instances, enabling reuse and readability.
- Gate-level primitives: and, or, nand, nor, xor, xnor, not, buf, with optional instance names.
- User-defined primitives (UDPs): truth-table-based primitives (`primitive ... table ... endtable`), useful for modelling non-standard gates.
- Adding delay to primitives: `and #2 g1(y, a, b);` gives a 2-time-unit inertial delay.

**Exam tip:** In structural Verilog, port order in the instance must match the module definition, or use named connections `.a(a)`.

## Quick self-check
1. Difference between a MUX and a demux? A MUX selects one of many inputs to one output; a demux routes one input to one of many outputs.
2. Write the full-adder sum and carry. S = A⊕B⊕Cin; Cout = AB + Cin(A⊕B).
3. What is a UDP? A user-defined primitive described by a truth table in Verilog.
