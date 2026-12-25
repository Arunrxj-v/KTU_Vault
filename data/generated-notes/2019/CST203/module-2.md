# Logic System Design (CST203) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module studies the standard combinational building blocks: multiplexers and demultiplexers, adders and subtractors, and decoders/encoders. Each block is described by its function, truth table, Boolean expression and typical cascading applications.

## Multiplexers and Demultiplexers

A **multiplexer (MUX)** is a selector: it connects one of 2ⁿ data inputs to a single output, chosen by n select lines.

- 2:1 MUX: Y = S′·I₀ + S·I₁. 4:1 MUX has two select lines; an 8:1 MUX has three.
- Boolean implementation: an n-select MUX realizes any n-variable function by tying each data input to the function value for the corresponding select combination (or to constants 0/1).
- Cascading: larger MUXes are built from smaller ones (a 4:1 from three 2:1 MUXes).
- Applications: data routing, parallel-to-serial conversion, function generation.

A **demultiplexer (DEMUX)** performs the inverse: it routes one input to one of 2ⁿ outputs selected by n lines. Together, MUX and DEMUX form the core of serial data transmission.

**Exam tip:** A 2ⁿ:1 MUX can implement any n-variable function directly; a 4:1 MUX can implement a 3-variable function by connecting the third variable to the data inputs.

## Adders (Half, Full, Ripple Carry, Look Ahead)

- **Half adder:** adds two bits. Sum S = A⊕B, carry C = A·B. Cannot accept an incoming carry.
- **Full adder:** adds three bits (A, B, Cin). S = A⊕B⊕Cin; Cout = A·B + Cin·(A⊕B). Two half adders plus an OR gate implement it.
- **Ripple-carry adder (RCA):** chain n full adders, with each carry feeding the next. Delay is proportional to n (worst case ≈ 2n gate delays), simple and cheap in area.
- **Carry look-ahead adder (CLA):** computes carries directly from generate (Gᵢ = AᵢBᵢ) and propagate (Pᵢ = Aᵢ⊕Bᵢ) signals: Cᵢ₊₁ = Gᵢ + PᵢCᵢ. This removes the ripple dependency, giving much faster addition at the cost of wider gates.
- Subtraction uses A + B′ + 1 (two's complement), with the carry-in set to 1.

**Exam tip:** The RCA/CLA trade-off (area vs delay) is a favourite short-answer question; remember G and P definitions.

## Decoders and Encoders

A **decoder** converts n input bits into one of 2ⁿ outputs (minterms): a 2:4 decoder with enable has outputs D₀..D₃ = E·m₀..E·m₃.

- Decoders plus OR gates implement Boolean functions in SOP form: use a decoder for the minterms and OR the required outputs.
- Typically includes an enable input, which allows easy expansion to larger decoders.

An **encoder** performs the reverse: an 8:3 encoder outputs the binary code of the active input line.

- Plain encoders assume exactly one active input; **priority encoders** handle multiple active inputs by encoding the highest-priority one (e.g. 74LS148).
- Encoders are used in keyboards, interrupt controllers and data compression of one-hot signals.

**Exam tip:** A 3:8 decoder with a NAND gate can implement any 3-variable function; an n-bit priority encoder needs n output lines plus a valid-input indicator.

## Quick self-check

1. How many select lines does a 16:1 MUX need? 4.
2. What is the carry expression of a full adder? Cout = AB + Cin(A⊕B).
3. Why is a priority encoder needed? A plain encoder gives wrong output when several inputs are active at once.
