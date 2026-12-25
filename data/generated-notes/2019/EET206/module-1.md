# Digital Electronics (EET206) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module lays the digital foundation: number systems and codes, signed-number arithmetic, logic gates and logic families, Boolean algebra and the Karnaugh-map method for simplifying logic expressions.

## Number systems and codes
- Binary (base 2), octal (8), decimal (10) and hexadecimal (16); conversion by repeated division for integers and repeated multiplication for fractions.
- ASCII: 7-bit character code.
- Excess-3: BCD plus 3 (self-complementing).
- Gray code: successive codes differ in one bit - used in position encoders.
- BCD: each decimal digit as a 4-bit binary group.

## Signed numbers and arithmetic
- Sign-magnitude: leftmost bit is sign.
- 1's complement: invert all bits.
- 2's complement: 1's complement + 1; the standard representation, with a unique zero.
- Subtraction A - B = A + (2's complement of B), discarding the carry.
- Range for n bits in 2's complement: -(2^(n-1)) to +(2^(n-1) - 1).
**Exam tip:** In 2's complement, overflow occurs when two same-sign operands give an opposite-sign result.

## Basic and universal gates
- Basic gates: AND (Y = A.B), OR (Y = A+B), NOT (Y = A').
- NAND and NOR are universal - any circuit can be built from either.
- XOR: Y = A'B + AB' (odd parity); XNOR (equality).
- Truth tables fully define a gate or circuit.

## TTL and CMOS
- TTL: bipolar transistors, 5 V supply, faster historically, high input current in the LOW state, noise margin about 0.4 V.
- CMOS: MOSFET pairs, rail-to-rail logic, very low static power, wider supply range, high input impedance but sensitive to static damage.
- Internal diagram: TTL NAND uses multi-emitter input transistor plus totem-pole output; CMOS NOR uses parallel p-MOSFETs and series n-MOSFETs (the dual of the CMOS NAND).
- Comparison: CMOS wins on power and packing density; TTL has better drive in some older families.

## Boolean laws and theorems
Commutative, associative, distributive; identities A + 0 = A, A.1 = A; annulment A + 1 = 1, A.0 = 0; idempotence A + A = A; complement A + A' = 1, A.A' = 0; absorption A + AB = A; A + A'B = A + B; De Morgan: (A+B)' = A'B' and (AB)' = A' + B'.

## SOP and POS forms
- Sum of products (SOP): OR of AND terms - minterms.
- Product of sums (POS): AND of OR terms - maxterms.
- Canonical forms list every row where the function is 1 (SOP) or 0 (POS).

## K-map simplification
Plot 1s (SOP) or 0s (POS) on a Gray-coded grid for 2-4 variables. Group adjacent cells in sizes 1, 2, 4, 8 (pairs, quads, octets), groups as large as possible, cells may overlap and wrap around the edges.
- Don't-care conditions (X) may be treated as 0 or 1 to make larger groups.
- Each group gives one product term; the minimal SOP is the OR of all group terms.
**Exam tip:** Always remove redundant groups: a cell already covered can still be merged into a larger group.

## Quick self-check
1. Why are NAND gates called universal? - Any logic function can be realised with NAND gates alone.
2. Convert -5 to 4-bit 2's complement. - 1011.
3. What is a don't-care condition? - An input combination whose output is irrelevant and can be used to enlarge K-map groups.
