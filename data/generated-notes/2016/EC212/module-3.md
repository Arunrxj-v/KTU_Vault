# Linear Integrated Circuits And Digital Electronics(Mc) (EC212) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the digital half of the subject from the ground up: number systems and conversions, Boolean algebra and simplification, then combinational building blocks such as adders, multiplexers and programmable arrays. These ideas are prerequisites for the sequential circuits and data converters in later modules.

## Number systems and conversions
Definition: Positional representations of numbers in different bases.
- Binary (base 2), octal (8), decimal (10) and hexadecimal (16).
- Binary to hex: group bits in fours from the radix point. Hex to binary: expand each digit.
- Decimal to another base: repeated division for the integer part, repeated multiplication for the fraction.
- Two's complement represents signed numbers: invert all bits and add one to negate.
**Past KTU question:** Convert the following: [365]10, [11111111]2, [F3F4]16; convert (10110101)2 to hexadecimal, (11011.101)2 to decimal, (5497)10 to octal, (A0F9.0EB)16 to decimal and (214)10 to another base.

## Boolean algebra and De Morgan's theorems
Definition: The algebra of binary variables with AND, OR and NOT.
- Identities: A + A' = 1, A A' = 0, A + AB = A, A + A'B = A + B.
- De Morgan: (A + B)' = A' B' and (AB)' = A' + B', proved by truth table or exhaustive cases.
- NAND and NOR are universal gates, so any function can be built from either alone.
**Past KTU question:** State and prove De Morgan's Theorem.

## K-map minimisation and don't-care conditions
Definition: A graphical method for minimising Boolean functions.
- Arrange minterms in Gray-code order so adjacent cells differ in one variable; group 1s in powers of two.
- Larger groups eliminate more variables; overlapping groups are allowed.
- Don't-care terms (invalid input combinations) may be treated as 0 or 1 to enlarge groups.
- Example: F(A,B,C,D) = sum m(1,2,3,4,5,6,7,12,13) simplifies by grouping the eight-cell block and the four-cell block.
**Past KTU question:** Minimise the following function using Karnaugh map and implement it with basic logic gates; explain the significance of don't care conditions.

## Combinational building blocks
Definition: Standard logic blocks whose outputs depend only on the current inputs.
- Half adder: S = A xor B, C = AB. Full adder: two half adders plus an OR; S = A xor B xor Cin.
- Half subtractor: D = A xor B, borrow = A'B; the full subtractor adds a borrow input.
- Multiplexer: 2^n data inputs, n select lines, one output; it implements any function by tying desired values on the data inputs.
- Demultiplexer/decoder performs the reverse; n-to-2^n outputs.
**Past KTU question:** Design and implement a half subtractor with a minimum number of gates; draw the truth table of a half subtractor and implement it using logic gates; design and implement a full adder with a minimum number of gates; use a multiplexer with 3 select inputs to implement F = sum m(0,1,2,3,4,10,11,14,15).

## Programmable logic devices
Definition: ICs whose internal logic is configured by the user.
- PLA: programmable AND array followed by a programmable OR array.
- PAL: programmable AND array with a fixed OR array (simpler and faster).
- PROM: fixed AND (decoder) and programmable OR.
- Compare them by flexibility, speed and cost; a PLA can share product terms between functions.
**Past KTU question:** With an example explain programmable logic array (PLA) and programmable array logic (PAL).

## Quick self-check
1. Convert F3F4 hex to binary.
   Answer: 1111 0011 1111 0100.
2. What is the use of don't-care terms?
   Answer: They represent impossible input combinations and can be grouped as 0 or 1 to simplify the function.
3. How many select lines does a 16:1 multiplexer need?
   Answer: Four.
