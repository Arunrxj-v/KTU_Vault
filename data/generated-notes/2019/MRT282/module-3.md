# FUNDAMENTALS OF ANALOG AND DIGITAL ELECTRONICS (MRT282) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 3 begins the digital-logic half of the course. It covers logic gates, De Morgan's theorems and K-map minimization, then the standard combinational blocks: adders, subtractors, code converters, encoders and decoders, and multiplexers and demultiplexers.

## Logic gates
A logic gate is the basic building block that performs a Boolean operation on binary inputs.
- Basic gates: AND (Y = A·B), OR (Y = A + B), NOT (Y = A').
- Derived gates: NAND, NOR, XOR (Y = A⊕B) and XNOR.
- NAND and NOR are universal gates - any function can be built from either alone.
- Each gate is described by its truth table and Boolean expression.

## De Morgan's theorems
Two laws expressing the duality between AND and OR under inversion.
- (A·B)' = A' + B'
- (A + B)' = A'·B'
- Proof by truth table: evaluate both sides for all input combinations and show the columns match.

**Exam tip:** Be ready to prove both theorems with truth tables.

## Minimization using K-map
A Karnaugh map is a graphical arrangement of the truth table used to simplify Boolean functions.
- Group adjacent 1s in powers of two (1, 2, 4, 8); larger groups eliminate more variables.
- Overlapping groups are allowed, and don't-care conditions may be treated as 0 or 1.
- Example: F(A,B) = Σ(0,1) groups together to give F = A'.

**Exam tip:** A 4-variable map is frequently asked - practise corner and edge pairs.

## Adder
- Half adder: S = A⊕B, C = A·B.
- Full adder: S = A⊕B⊕C_in, C_out = A·B + C_in(A⊕B).
- A ripple-carry adder chains n full adders for n-bit addition.

## Subtractor
- Half subtractor: D = A⊕B, borrow = A'·B.
- A full subtractor also accepts a borrow input.
- Subtraction A - B can be done with an adder: A + 2's complement of B = A + B' + 1.

## Code converters
- Binary to Gray: G = B for the MSB; G_i = B_i ⊕ B_{i+1}.
- Gray to Binary: B = G for the MSB; B_i = B_{i+1} ⊕ G_i.
- Example: binary 1011 → gray 1110.
- Implemented with XOR gates.

## Encoders and decoders
- Encoder: 2^n input lines → n output lines (an 8-to-3 encoder; the syllabus writes it as 3×8). A priority encoder resolves several simultaneous inputs.
- Decoder: n inputs → 2^n outputs (a 3-to-8 decoder; syllabus 8×3); exactly one output is active for each input code.
- Decoders are used for address decoding; encoders for keyboard and data coding.

## Multiplexers and demultiplexers
- MUX: 2^n data inputs → 1 output chosen by n select lines (8-to-1 MUX; syllabus 1×8).
- DEMUX: 1 input → 2^n outputs (1-to-8 DEMUX; syllabus 8×1).
- An 8-to-1 MUX needs three select lines and can implement Boolean functions directly.

## Quick self-check
1. **Q:** State De Morgan's theorems. **A:** (A·B)' = A' + B' and (A + B)' = A'·B'.
2. **Q:** Give the half-adder outputs. **A:** S = A⊕B and C = A·B.
3. **Q:** How many select lines does an 8-to-1 multiplexer need? **A:** Three, since 2³ = 8.
