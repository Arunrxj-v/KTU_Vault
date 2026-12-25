# Digital Electronics (EET206) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds combinational logic blocks from the gates of Module 1: adders and subtractors, comparators, parity circuits, encoders, decoders, multiplexers and demultiplexers, with the BCD-to-seven-segment decoder as the practical display example.

## Adders and subtractors
- Half adder: S = A xor B, C = A.B.
- Full adder: S = A xor B xor Cin, Cout = AB + Cin(A xor B); built from two half adders and an OR gate.
- Half subtractor: D = A xor B, Borrow = A'.B.
- Full subtractor: D = A xor B xor Bin, Bout = A'B + A'Bin + B Bin.
- A 4-bit parallel binary adder/subtractor uses full adders with XOR-controlled inversion of B and Cin = 1 for subtraction (2's complement).
**Exam tip:** Draw the FA block and show that SUB = ADD with B inverted and carry-in set.

## Comparators
A magnitude comparator determines A > B, A = B, A < B. For each bit: A>B = A Bi', A<B = Ai' B, and equality = (A xor B)'. Cascading from the most significant bit gives a word comparator (IC 7485 style).

## Parity generators and checkers
A parity bit makes the number of 1s even (even parity) or odd. Generator = XOR tree of data bits; checker = XOR tree including the received parity bit - zero indicates no single-bit error. Simple detection of odd numbers of errors only (no correction).

## Encoders and decoders
- Encoder: 2^n inputs to n outputs, e.g. octal-to-binary; priority encoders resolve simultaneous inputs.
- Decoder: n inputs to 2^n outputs, e.g. 2-to-4, 3-to-8; each output is a minterm.
- BCD-to-seven-segment decoder: converts a 4-bit BCD digit to the a-g segment lines driving a common-cathode/anode display; invalid codes (10-15) may be blanked.

## Multiplexers and demultiplexers
- Multiplexer (data selector): 2^n data inputs, n select lines, one output. Y = sum over i of (Di . mi).
- Boolean implementation: a 2^n:1 MUX can realise any n-variable function by tying each data input to 0 or 1 (or to a variable for fewer select lines than variables).
- Demultiplexer: one input to 2^n outputs selected by n lines (also a decoder with enable).
- Applications: data routing, parallel-to-serial conversion, function generation.

## Quick self-check
1. Write the full adder sum expression. - S = A xor B xor Cin.
2. How many select lines does a 16:1 multiplexer need? - Four.
3. What does a parity checker detect? - Single-bit (odd-count) errors.
