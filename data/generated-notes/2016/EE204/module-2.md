# Digital Electronics and Logic Design (EE204) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers combinational logic design: Boolean algebra axioms and theorems, canonical SOP/POS forms, minterms and maxterms, logic minimisation with algebra and Karnaugh maps (including don't cares), code converters, and modelling concurrent functionality in Verilog with continuous assignments.

## Boolean algebra
Operations: AND (·), OR (+), NOT (′). Axioms: identity, commutative, associative, distributive, complement (x + x′ = 1, x·x′ = 0).

Useful theorems:
- Idempotence: x + x = x
- Absorption: x + xy = x
- De Morgan: (x + y)′ = x′y′; (xy)′ = x′ + y′
- Consensus: xy + x′z + yz = xy + x′z

**Exam tip:** De Morgan's laws explain why NAND and NOR are universal.

## Canonical forms, minterms and maxterms
- Minterm m_i: a product term true for exactly one input combination; canonical SOP is the OR of the minterms where f = 1: f = Σm(...).
- Maxterm M_i: a sum term false for exactly one combination; canonical POS is the AND of maxterms where f = 0: f = ΠM(...).
- Minterm-maxterm equivalence: m_i′ = M_i, and a function's SOP form can be converted to POS by taking the complementary indices.

**Exam tip:** Σm(1,3,5) equals ΠM(0,2,4,6,7) for a 3-variable function.

## Logic minimisation
- Algebraic minimisation: repeated pairing (x + x′), consensus, absorption.
- K-map: group 1s in powers of two (1, 2, 4, 8), overlapping allowed, wrap-around allowed; each group removes variables that change. Prime implicants are maximal groups, and essential prime implicants cover unique cells.
- Don't cares (X or d): combinations that never occur or whose output doesn't matter; treat as 1 when it enlarges a group, as 0 otherwise.
- Example: f(A,B,C) = Σm(0,1,3,5,7) groups to f = A + B′C′... (work it out on the map).

Code converters: e.g., BCD to 7-segment, binary to Gray, Gray to binary. Gray code changes one bit at a time, useful for encoders and error reduction.

## Verilog: modelling concurrent functionality
Continuous assignment drives a net continuously, modelling combinational logic:

```verilog
assign y = (a & b) | (c ^ d);      // with logical operators
assign mux = sel ? in1 : in0;       // conditional operator
assign #5 delayed = a & b;          // with delay
```

- Continuous assignment re-evaluates whenever any right-hand operand changes (concurrent, not sequential).
- Logical operators (&&, ||, !) vs bitwise (&, |, ~): the former give 1-bit results.
- Delay (#n) is used in simulation, not in synthesizable hardware.

**Exam tip:** Multiple `assign` statements execute concurrently; order in the file does not matter, unlike procedural blocks.

## Quick self-check
1. State De Morgan's laws. (x+y)′ = x′y′ and (xy)′ = x′+y′.
2. Convert Σm(0,2) for 2 variables to POS. f = 1 for 00,10 so f = B′; POS = ΠM(1,3) = (A+B′)(A′+B′) = B′.
3. What does a don't-care do in a K-map? It can be grouped as either 1 or 0 to simplify the expression.
