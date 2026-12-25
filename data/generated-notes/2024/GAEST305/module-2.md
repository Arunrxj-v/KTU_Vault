# DIGITAL ELECTRONICS AND LOGIC DESIGN (GAEST305) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module develops Boolean algebra and combinational logic analysis, canonical SOP and POS forms, minimisation by algebra and Karnaugh map (including don't cares), and code converters. It closes with Verilog continuous assignment, including logical, conditional and delayed assignments.

## Boolean algebra: operations, axioms and theorems
- Basic operations are AND, OR and NOT; axioms include identity, complement, commutativity, associativity and distributivity.
- Key theorems: absorption (A + AB = A), De Morgan's laws ((A·B)' = A' + B', (A + B)' = A'·B') and consensus.
- Algebraic manipulation reduces a Boolean function to a minimal expression.
**Exam tip:** De Morgan's laws bridge AND/NAND and OR/NOR forms - use them to convert expressions.

## Combinational logic analysis: canonical SOP and POS
- A truth table lists the output for every input combination; each 1 row gives a minterm and each 0 row a maxterm.
- Canonical SOP: OR of all minterms where the output is 1, written Σm(...).
- Canonical POS: AND of all maxterms where the output is 0, written ΠM(...).
- Minterm and maxterm equivalence: m_i' = M_i, so Σm(1,3) = ΠM(0,2).
**Exam tip:** SOP is convenient from 1s and POS from 0s - choose the shorter list.

## Logic minimisation: algebraic and K-map
- Algebraic minimisation applies identities to remove redundant literals.
- Karnaugh map: group adjacent 1s in powers of two (1, 2, 4, 8), use the largest groups, cover every 1, and remember wrap-around adjacency.
- Don't-care conditions (X) may be treated as 0 or 1 to enlarge groups.
- Minimal SOP comes from groups of 1s; minimal POS from groups of 0s.
**Exam tip:** A K-map group of 2^k cells removes k variables from the term - the largest group gives the simplest product.

## Code converters
- Converters translate one code into another, e.g. binary to BCD, BCD to excess-3, binary to Gray.
- Gray code: Gn-1 = Bn-1 and Gi = Bi+1 ⊕ Bi, so adjacent codes differ by one bit.
- Seven-segment decoding maps 4-bit BCD to segment patterns a-g.
**Exam tip:** XOR is the heart of Gray-code conversion - a small XOR network implements it.

## Verilog continuous assignment
- Continuous assignment drives a net: `assign y = a & b;`.
- With logical operators: `assign y = (a | b) & ~c;`.
- Conditional (ternary) assignment models a multiplexer: `assign y = sel ? a : b;`.
- Delay in continuous assignment: `assign #5 y = a ^ b;` models propagation delay.
**Exam tip:** Continuous assignments are concurrent dataflow statements - order in the file does not matter, unlike procedural code.

## Quick self-check
1. What is canonical SOP? - The OR of all minterms for which the output is 1.
2. Why use don't cares in a K-map? - They may be grouped as 0 or 1 to form larger groups and simpler expressions.
3. What does a conditional continuous assignment model? - A multiplexer: assign y = sel ? a : b.
