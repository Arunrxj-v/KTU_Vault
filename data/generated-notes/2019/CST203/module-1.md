# Logic System Design (CST203) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module covers Boolean minimization and the basic building blocks of digital logic. You will simplify switching functions with Karnaugh maps and the Quine-McCluskey tabular method, and recognize the gate set from which every other gate can be built.

## K-Map Simplification (4 & 5 variables)

A Karnaugh map is a grid representation of a Boolean function in which adjacent cells differ in exactly one variable, so adjacent 1s can be merged.

- **4-variable map:** 16 cells arranged in Gray-code order (rows AB = 00, 01, 11, 10; columns CD likewise).
- **5-variable map:** two 4×4 maps (one for E = 0, one for E = 1); cells in the same position on both maps are also adjacent.
- Group 1s in powers of two (1, 2, 4, 8, 16), as large as possible, with groups allowed to wrap around edges and corners.
- Each group of 2ᵏ cells eliminates k variables: an 8-cell group leaves one variable, a 4-cell group leaves two.
- Use **don't-cares** (X) as 1s or 0s, whichever enlarges a group; every 1 must be covered at least once.

Example: F(A,B,C,D) = Σ(0,2,5,7,8,10,13,15). The cells 0, 2, 8, 10 form a 4-cell block with B = 0, D = 0 (A and C vary) → term B′D′. The cells 5, 7, 13, 15 form a block with B = 1, D = 1 → term BD. Hence F = B′D′ + BD.

**Exam tip:** Always draw the map in Gray-code order; a wrong column order is the most common mistake.

## Quine-McCluskey Method

A tabular, programmable alternative to the K-map for functions with many variables.

- Write each minterm in binary, grouped by the number of 1s.
- Combine terms that differ in exactly one bit, marking combined terms; the differing bit is replaced by a dash (−).
- Repeat on the new terms until no further combination is possible; unmarked terms are **prime implicants**.
- Build the **prime implicant chart** (rows = prime implicants, columns = minterms) and select essential prime implicants covering unique minterms.
- Solve the remaining covering problem (Petrick's method or judicious choice) for a minimal cover.

Example: Σm(0,1,3,7). First-round combinations give 00− (m0, m1), 0−1 (m1, m3) and −11 (m3, m7). The essential prime implicants are 00− and −11, which uniquely cover m0 and m7, so F = A′B′ + BC.

**Exam tip:** Quine-McCluskey is exact and checkable by hand for 4-5 variables; mention the two phases: prime implicant generation and cover selection.

## Logic Gates & Universal Gates

- Basic gates: AND (Y = A·B), OR (Y = A + B), NOT (Y = A′).
- Derived gates: NAND (Y = (A·B)′), NOR (Y = (A + B)′), XOR (Y = A⊕B, 1 when inputs differ) and XNOR (equality).
- **Universal gates** are NAND and NOR: each alone can realize AND, OR and NOT.
  - NOT from NAND: tie both inputs together; AND from NAND: NAND followed by NOT.
  - NOT from NOR: tie inputs; OR from NOR: NOR followed by NOT.
- NAND implementations are favoured in CMOS technology because they are cheaper/faster to fabricate than AND-OR.

**Exam tip:** "Realize F using only NAND gates" means double-negate the SOP expression and apply De Morgan: F = ((AB)′·(CD)′)′.

## Quick self-check

1. How many cells does a 5-variable K-map have? 32 (two 16-cell maps).
2. What is a prime implicant? A product term that cannot be combined with another term to eliminate a variable.
3. Why are NAND and NOR universal? Any Boolean function can be built using only one of them.
