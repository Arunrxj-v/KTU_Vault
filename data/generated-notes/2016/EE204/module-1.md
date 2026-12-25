# Digital Electronics and Logic Design (EE204) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces digital abstraction: number systems and conversions, binary arithmetic with signed numbers, fixed- and floating-point representation, logic gates and their DC specifications including noise margins, driving loads, and a first look at Verilog HDL constructs.

## Digital abstraction and number systems
Digital systems map continuous voltages onto discrete logic values 0 and 1 within defined ranges. Number systems:

- Binary (base 2), hexadecimal (base 16), decimal (base 10), octal.
- Grouping bits: 4 bits = 1 hex digit, 8 bits = 1 byte.
- Base conversion: repeated division by the target base for the integer part; repeated multiplication for the fraction.

Example: 1101 0110₂ = D6₁₆ = 214₁₀.

## Binary arithmetic and signed numbers
- Unsigned addition/subtraction with carries and borrows.
- Signed representations: sign-magnitude, 1's complement, 2's complement. In 2's complement, negation is invert plus one, and addition/subtraction use the same adder (subtract by adding the 2's complement).
- Overflow occurs when the result's sign is inconsistent with the operand signs.
- Range with n bits in 2's complement: −2^{n−1} to 2^{n−1} − 1.

**Exam tip:** 2's complement is preferred in hardware because it has a single zero and a unified adder.

## Fixed-point and floating-point number systems
- Fixed-point: an implied binary point; Q-format Qm.n gives m integer and n fractional bits. Range and precision trade off.
- Floating-point: sign, exponent, mantissa, following IEEE 754 (e.g., 32-bit: 1 sign, 8 exponent with bias 127, 23 fraction). Value = (−1)^S × 1.M × 2^{E−127}. It gives a large dynamic range at the cost of precision.

**Exam tip:** Be able to convert a decimal such as 6.5 to binary fixed point (110.1) and explain the IEEE 754 fields.

## Basic gates and logic levels
Gates: buffer, inverter (NOT), AND, OR, NAND, NOR, XOR, XNOR. NAND and NOR are universal gates.

- Logic levels: V_OH, V_OL, V_IH, V_IL.
- Input/output DC specifications: V_IH(min), V_IL(max), V_OH(min), V_OL(max), fan-out limits.
- Noise margins: NM_H = V_OH(min) − V_IH(min); NM_L = V_IL(max) − V_OL(max). Larger margins mean better noise immunity.
- Power supplies, propagation delay, power dissipation.

## Driving loads
A gate output must source/sink current for other gate inputs, resistive loads, or LEDs. LED drive requires a series resistor limiting current: R = (V_supply − V_LED − V_OL)/I_LED. Fan-out is limited by input current and output drive capability.

**Exam tip:** When connecting an LED, check whether the output sinks or sources current, and size R accordingly.

## Verilog (Part 1)
- HDL abstraction: behavioural, structural, and dataflow descriptions.
- Modern digital design flow: specification → HDL → simulation → synthesis → place and route → verification.
- Verilog constructs: data types (wire, reg, integer, parameter), the module (port declarations), and operators (bitwise, logical, arithmetic, relational, reduction, conditional).

Example:
```verilog
module and_gate(input a, b, output y);
  assign y = a & b;
endmodule
```

**Exam tip:** `wire` is for continuous assignments; `reg` is needed for procedural blocks.

## Quick self-check
1. Compute 1011₂ − 0110₂ in 2's complement. 1011 − 0110 = 0101 (5).
2. Write the noise margin formulas. NM_H = V_OH − V_IH; NM_L = V_IL − V_OL.
3. Which Verilog data type is used with `assign`? wire.
