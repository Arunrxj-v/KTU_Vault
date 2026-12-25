# DIGITAL ELECTRONICS AND LOGIC DESIGN (GAEST305) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers MSI logic and digital building blocks: decoders, encoders, multiplexers and demultiplexers; arithmetic circuits (adders, subtractors, comparators); and structural design with hierarchy, gate primitives, user-defined primitives and delays.

## Decoders
- An n-to-2^n decoder activates one of 2^n outputs for each input code.
- One-hot decoder: exactly one output is high - useful for control signals and state encoding.
- Seven-segment decoder: BCD input drives segments a-g (common-anode or common-cathode polarity).
- Decoders implement Boolean functions by ORing the selected minterm outputs.
**Exam tip:** A decoder with an OR gate at its outputs is a general-purpose minterm generator.

## Encoders, multiplexers and demultiplexers
- Encoder: 2^n-to-n, compresses active inputs into a binary code; a priority encoder resolves simultaneous inputs by priority.
- Multiplexer (2^n:1): selects one of many data inputs using n select lines - a digital switch and a universal logic element.
- Demultiplexer (1:2^n): routes one input to a selected output.
**Exam tip:** A 2^n:1 mux can implement any n-variable function by tying inputs to 0, 1 or a variable - a favourite exam trick.

## Arithmetic circuits: adders, subtractors and comparators
- Half adder: S = A ⊕ B, C = AB.
- Full adder: S = A ⊕ B ⊕ Cin, Cout = AB + Cin(A ⊕ B); ripple-carry chains full adders.
- Half subtractor: D = A ⊕ B, Borrow = A'B; the full subtractor adds borrow-in.
- Comparator: equality from XNOR of all bits; magnitude from the most significant differing bit.
- A ripple-carry adder's worst-case delay grows with word length; carry-lookahead logic trades more gates for a shorter critical path.
**Exam tip:** A - B equals A + (2's complement of B) with Cin = 1 - reuse an adder instead of building a subtractor.

## Structural design and hierarchy
- Structural modelling instantiates lower-level modules: `full_adder fa(.a(a), .b(b), .cin(c), .sum(s), .cout(co));`
- Gate-level primitives: and, or, not, nand, nor, xor, xnor.
- User-defined primitives (UDPs) define custom functions with a truth table.
- Delays can be added to primitives and instances (`#(2)`), modelling gate and wire delay.
- Structural hierarchy separates a datapath into reusable blocks (adder, mux, decoder), each verified independently.
**Exam tip:** Hierarchy means design once and instantiate many - it mirrors block diagrams and keeps large designs manageable.

## Quick self-check
1. How many outputs does a 3-to-8 decoder have? - Eight, one active for each input code.
2. What are the sum and carry of a half adder? - S = A ⊕ B and C = AB.
3. What is a UDP? - A user-defined primitive, a custom function described by a truth table.
