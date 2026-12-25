# LOGIC CIRCUIT DESIGN (PBECT304) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers binary representation and arithmetic, Boolean algebra for minimising logic expressions, Karnaugh maps and universal-gate implementation.

## Number systems representation and conversions
A number system is defined by its base (radix) r and digits 0..r-1, with positional weights r^i.
- Binary (2), octal (8), decimal (10) and hexadecimal (16) are the standard set.
- Binary to decimal: sum each bit times its weight, e.g. (1101)₂ = 13; decimal to binary: repeated division by 2, reading remainders upward.
- Binary to octal/hex: group bits in 3s or 4s from the radix point outward.

## Arithmetic of binary number systems
- Addition: 0+0=0, 0+1=1, 1+1=10 (sum 0, carry 1), 1+1+1=11.
- Subtraction uses borrow: 0−1 borrows 2 (10₂); multiplication is repeated shift-and-add.
- In 2's complement, A − B = A + (2's complement of B), discarding the final carry.

## Signed and unsigned numbers
Unsigned numbers use all bits for magnitude; signed numbers need a sign convention.
- Sign-magnitude: the MSB is the sign (0 = +, 1 = −) and there are two zeros.
- 1's complement inverts every bit; 2's complement adds 1, has one zero, and turns subtraction into addition.
- For n bits the 2's-complement range is −2^(n−1) to +2^(n−1) − 1; overflow occurs when the carries into and out of the sign bit differ.

**Exam tip:** 2's complement is the standard representation - expect a range or overflow question.

## BCD
Binary-coded decimal encodes each decimal digit as its own 4-bit group.
- Digits 0000–1001 are valid; 1010–1111 are invalid.
- Arithmetic needs correction: if a 4-bit sum exceeds 9 or produces a carry, add 0110 (6).


## Boolean algebra - theorems
Boolean algebra operates on {0,1} with AND (·), OR (+) and NOT (′).
- Identity: A+0=A, A·1=A; null: A+1=1, A·0=0; idempotent: A+A=A, A·A=A.
- Complement: A+A′=1, A·A′=0; distributive: A(B+C) = AB+AC; absorption: A+AB = A, A+A′B = A+B.
- De Morgan: (A+B)′ = A′·B′ and (A·B)′ = A′+B′.


## Sum of product and product of sum simplification
- SOP is an OR of AND terms (AB′ + A′C); POS is an AND of OR terms ((A+B′)(A′+C)).
- Simplify by removing redundant terms, combining terms that differ in one variable (XY + XY′ = X), and factoring for POS.
- SOP suits NAND implementation; POS suits NOR implementation.

## Canonical forms - min term and max term
- A minterm is a product term containing every variable once (AB′C = m₅); a maxterm is a sum term containing every variable once (M₅ = A′+B+C′).
- Canonical SOP sums the minterms where f = 1; canonical POS multiplies the maxterms where f = 0.
- Since mᵢ′ = Mᵢ, Σm(0,2) = ΠM(1,3).

## Simplification using Karnaugh map (up to 4 variables)
A K-map is a grid where adjacent cells differ in exactly one variable.
- Cells are ordered in Gray code (00, 01, 11, 10), and the map wraps around its edges.
- Group 1s into rectangles of 1, 2, 4, 8 or 16 cells - as large as possible, with as few groups as possible.
- A group of 2ᵏ cells eliminates k variables; don't-cares (X) may be treated as 1 or 0 to enlarge groups.

**Exam tip:** For POS, group the 0s and read maxterms; overlapping groups are legal.

## Implementation of Boolean expressions using universal gates
NAND and NOR are universal: any Boolean function can be built from either alone.
- NOT from NAND: tie the inputs together (A NAND A = A′); AND from NAND: NAND then invert.
- OR from NAND: invert the inputs, then NAND (De Morgan); SOP maps to NAND-NAND, POS to NOR-NOR.

**Exam tip:** Replace every gate of an AND-OR circuit (including the final OR) with a NAND - bubble-pushing justifies it.

## Quick self-check
1. Convert (101101)₂ to decimal and hexadecimal. - 45 decimal; 0x2D.
2. What is the 4-bit 2's-complement range? - −8 to +7.
3. Why is NAND universal? - NOT, AND and OR can all be made from NAND.
