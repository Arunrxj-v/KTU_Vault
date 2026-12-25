# LOGIC CIRCUIT DESIGN (ECT203) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module reviews number systems and binary arithmetic, then builds the Boolean-algebra toolkit: theorems, canonical forms, K-map simplification and universal-gate implementation.

## Number systems and binary arithmetic
- Bases: binary (2), octal (8), decimal (10), hexadecimal (16); conversion by positional expansion or repeated division.
- Binary arithmetic: addition with carries; subtraction by 2's complement, A − B = A + B̄ + 1; multiplication as repeated shift-and-add.
- Signed numbers: sign-magnitude, 1's complement and 2's complement (for n bits the range is −2^(n−1) to 2^(n−1) − 1).
- BCD: each decimal digit is a 4-bit code; codes 1010–1111 are invalid; BCD addition needs a +6 correction when a nibble sum exceeds 9.
- Example: (25)₁₀ = (11001)₂ = (19)₁₆.

## Boolean algebra
- Postulates: x + 0 = x, x·0 = 0, x + 1 = 1, x·1 = x, x + x = x, x·x = x, x + x̄ = 1, x·x̄ = 0.
- Theorems: commutativity, associativity, distributivity, absorption (x + xy = x), and De Morgan's laws (x + y)̄ = x̄ ȳ, (xy)̄ = x̄ + ȳ.
- Canonical forms: sum of products (SOP, minterms) F = Σ m(...) and product of sums (POS, maxterms) F = Π M(...).
- A minterm m_i contains all variables and is 1 for exactly the input combination equal to i; a maxterm M_i is its complement (0 at that index).

## K-map simplification and universal gates
- Karnaugh map up to 4 variables: group 1s in powers of two (1, 2, 4, 8); groups may wrap around edges; each group drops the variables that change inside it.
- Don't-care conditions (X) may be included in a group when they help.
- Universal gates: NAND and NOR implement any function alone: NOT = NAND(x, x); AND = NAND followed by NOT; OR = De Morgan on NANDs.
- Example: F(A,B,C) = Σ(1,3,5,7) simplifies to C.
**Exam tip:** always minimize the number of literals; a K-map solution with unnecessary overlapping groups usually indicates an error.

## Quick self-check
1. Why is NAND called a universal gate? - Any Boolean function can be built using NAND gates alone (NOT, AND and OR via De Morgan).
2. Convert (25)₁₀ to binary and hexadecimal. - 11001₂ = 19₁₆.
3. What is a minterm? - A product term containing all variables exactly once, equal to 1 for exactly one input combination.
