# Digital Electronics (RAT205) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module lays the mathematical foundation of digital electronics: number systems and codes, binary arithmetic, Boolean algebra, logic gates and logic minimisation. Every later combinational and sequential circuit depends on these ideas.

## Number systems and conversions
- **Binary** (base 2, digits 0-1), **octal** (base 8), **decimal** (base 10) and **hexadecimal** (base 16, digits 0-9 and A-F).
- To convert decimal to any base: divide repeatedly by the base and read remainders upward for the integer part; multiply the fraction repeatedly and read carries downward.
- Binary to octal/hex: group bits in threes/fours from the binary point.
- Example: (1101.01)₂ = 13.25₁₀ = D.4₁₆.

**Exam tip:** Practise fractional conversions - they appear in nearly every first exam question.

## Binary codes
- **BCD (8421):** each decimal digit is coded as four bits; only 0000-1001 are valid. 9₁₀ = 1001.
- **Excess-3 (XS-3):** BCD plus 3 (0011); it is a self-complementing code.
- **Gray code:** successive numbers differ in exactly one bit; used in encoders and to avoid glitches. Convert binary to Gray by g_i = b_i ⊕ b_{i+1}.
- BCD is not the same as binary: 25₁₀ = 0010 0101 in BCD but 11001 in binary.

## Binary addition and subtraction
- Addition rules: 0+0=0, 0+1=1, 1+0=1, 1+1=10 (sum 0, carry 1).
- Subtraction rules: 0-0=0, 1-0=1, 1-1=0, 0-1=1 with a borrow.
- Subtraction by complement: A - B = A + 2's complement of B (discard the final carry). 1's complement is formed by inverting bits; 2's complement adds one.
- Signed numbers: sign-magnitude, 1's complement and 2's complement; 2's complement is standard in arithmetic hardware.

## Boolean algebra: laws and theorems
- **Basic:** A + 0 = A, A · 1 = A, A + 1 = 1, A · 0 = 0, A + A = A, A · A = A.
- **Complement:** A + A' = 1, A · A' = 0.
- **Commutative, associative and distributive:** A + (B·C) = (A+B)(A+C) is the Boolean distributive law.
- **Absorption:** A + AB = A, A(A + B) = A.
- **De Morgan's theorems:** (A + B)' = A'B' and (AB)' = A' + B'.

**Exam tip:** De Morgan's theorems are the key to converting between AND/OR forms and to NAND/NOR implementations.

## Logic gates and universal gates
- **Basic gates:** AND (Y = AB), OR (Y = A+B) and NOT (Y = A').
- **Derived gates:** NAND, NOR, XOR (Y = A⊕B) and XNOR.
- **Universal gates:** NAND and NOR can each realise any logic function.
  - NOT from NAND: A NAND A.
  - AND from NAND: (A NAND B) NAND itself.
  - OR from NAND: (A NAND A) NAND (B NAND B).
- XOR is useful for parity, adders and comparators.

## SOP and POS: minterms and maxterms
- **Minterm:** a product term containing every variable once, true for one input combination; **maxterm:** a sum term false for one combination.
- **SOP (sum of products)** is a sum of minterms, e.g. F = Σm(1,3,5); **POS (product of sums)** is a product of maxterms, F = ΠM(0,2).
- Any truth table can be written in canonical SOP or POS; SOP maps naturally to AND-OR (or NAND-NAND) networks.
- Conversion: F in SOP ↔ F' in POS, using De Morgan.

## Karnaugh map minimisation
- A K-map arranges truth-table cells so adjacent cells differ in one variable; group 1s in powers of two (1, 2, 4, 8) to remove variables.
- Use the largest possible groups, allow overlap, and wrap around edges; a group of 2ⁿ cells removes n variables.
- **Don't-care conditions** (X) may be treated as 0 or 1 to enlarge groups; use them only when they help.
- For up to 4 variables: 2-variable (2×2), 3-variable (2×4) and 4-variable (4×4) maps.

## Quick self-check
1. Convert 1101₂ to decimal. - 13.
2. State De Morgan's theorem. - (A+B)' = A'B' and (AB)' = A' + B'.
3. Why are NAND and NOR called universal gates? - Because any logic function can be built using only one of them.
