# Digital Electronics (PCMRT402) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Boolean algebra provides the mathematics for combinational logic. This module covers the laws and postulates, De Morgan's theorem, canonical and minimal forms (SOP/POS), Karnaugh map simplification up to four variables, the Quine-McCluskey method, universal gates, and a comparison of TTL and CMOS families.

## Laws and postulates
- Identity: A + 0 = A; A · 1 = A
- Null: A + 1 = 1; A · 0 = 0
- Idempotent: A + A = A; A · A = A
- Complement: A + A' = 1; A · A' = 0
- Involution: (A')' = A
- Commutative, associative and distributive laws: A(B + C) = AB + AC
- Absorption: A + AB = A; A(A + B) = A
- Consensus: AB + A'C + BC = AB + A'C

**De Morgan's theorem:** (A + B)' = A'B' and (AB)' = A' + B'. It converts between AND and OR forms and is the basis of NAND/NOR implementations.

## Canonical forms: SOP and POS
A **minterm** is a product term containing every variable once (true or complemented); a **maxterm** is the corresponding sum term. A truth table can be written as:

- **Sum of products (SOP):** OR of all minterms where output = 1. Canonical SOP = sum of minterms, denoted Sigma m(1, 3, 5).
- **Product of sums (POS):** AND of maxterms where output = 0, denoted Pi M(...).

Canonical forms are unique but not minimal. Combining terms with the identity A + A' = 1 removes a variable.

## Karnaugh map simplification
A K-map arranges cells in Gray order so adjacent cells differ in one variable.
- Group 1, 2, 4, 8... cells in powers of two, as large as possible, allowing wrap-around edges and overlapping groups.
- Each group eliminates the changing variables.
- **Don't-care** conditions (output irrelevant) can be grouped as 0 or 1.

For 4 variables, a 4x4 map holds 16 cells; a quad removes two variables and an octet removes three. Choose the grouping covering all 1s with the fewest, largest groups.

## Quine-McCluskey method
A tabular, programmable alternative that gives a guaranteed minimal SOP:
1. Write each minterm in binary and group by the number of 1s.
2. Combine terms differing in exactly one bit, marking combined terms, giving implicants with a dash.
3. Repeat until no more combinations.
4. Build a prime implicant chart and select essential prime implicants, then a minimum cover.

## Universal gates
**NAND** and **NOR** are universal: any Boolean function can be built from either alone.
- NOT from NAND: tie both inputs together.
- AND from NAND: NAND followed by a NAND inverter.
- OR from NAND: invert inputs, then NAND (De Morgan).
- A NAND-NAND implementation corresponds directly to an SOP expression.

## TTL and CMOS logic families
| Feature | TTL | CMOS |
|---|---|---|
| Building block | Bipolar transistors (multi-emitter input, totem-pole output) | Complementary NMOS/PMOS pairs |
| Power | Higher static power | Very low static power, dynamic power at switching |
| Speed | Moderate | High (modern processes) |
| Noise margin | Moderate | Good, improves with supply |
| Fan-out | Limited by current | Large (capacitive) |

**TTL NAND:** the multi-emitter input transistor performs the AND, the phase-splitter drives the totem-pole output stage which gives fast rise/fall and a strong pull-up. **CMOS NOR:** series PMOS pull-up and parallel NMOS pull-down, so output is 1 only when both inputs are 0.

**Exam tip:** Always state the theorem used when simplifying - marks are given for steps.

## Quick self-check
1. Express OR using only NAND gates. - Invert each input, then NAND.
2. How many cells in a 4-variable K-map group can remove 3 variables? - An octet (8 cells).
3. Why does CMOS consume little static power? - One transistor of each complementary pair is always off.
