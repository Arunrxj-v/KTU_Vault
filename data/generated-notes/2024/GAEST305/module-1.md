# DIGITAL ELECTRONICS AND LOGIC DESIGN (GAEST305) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces digital abstraction, number systems and binary arithmetic, fixed- and floating-point representation, basic logic gates, DC specifications and noise margins, and driving loads. It closes with Verilog Part 1: HDL abstraction, the modern design flow, data types, modules and operators.

## Digital abstraction and number systems
Digital systems map continuous physical quantities onto the discrete logic values 0 and 1.
- Binary is base 2 and hexadecimal is base 16; four binary bits group into one hex digit.
- Base conversion uses repeated division by the target base for integers and repeated multiplication for fractions.
- Powers of two and bit weighting simplify conversions between binary, octal and hex.
**Exam tip:** Group bits from the binary point outward in 4s (hex) or 3s (octal) - the fastest hand conversion.

## Binary arithmetic, signed numbers and fixed point
- Binary addition follows the carry rules; subtraction uses borrow or, better, 2's complement addition.
- Signed representations: sign-magnitude, 1's complement and 2's complement; 2's complement is standard.
- For n bits the 2's complement range is -2^(n-1) to 2^(n-1) - 1.
- Fixed-point numbers use an implied binary point (e.g. Qm.n), trading range for fractional precision.
**Exam tip:** To negate a 2's complement number, invert all bits and add 1.

## Floating-point number systems
- A floating-point number stores sign, mantissa (significand) and exponent: value = (-1)^s × 1.m × 2^(e-bias).
- The exponent sets range and the mantissa sets precision; normalisation removes leading zeros.
- IEEE 754-style formats (single/double) reserve fields for the exponent bias and special values (zero, infinity, NaN).
**Exam tip:** Floating point gives wide range but limited precision - never compare two floats for exact equality.

## Logic gates
- Basic gates: buffer, inverter (NOT), AND, OR; universal gates NAND and NOR; XOR and XNOR.
- Truth tables, Boolean expressions and gate symbols describe the same function.
- NAND and NOR are universal - any function can be built from either.
**Exam tip:** XOR is 1 when inputs differ and XNOR is 1 when they match - used for parity and comparison.

## Digital circuit operation: logic levels, DC specifications and noise margins
- Logic levels are ranges, not exact voltages: VIH and VIL at the input, VOH and VOL at the output.
- Noise margins: NMH = VOH - VIH and NML = VIL - VOL; a larger margin means better noise immunity.
- The power supply sets the logic-family voltage (e.g. 3.3 V or 5 V); power and ground bounce affect reliability.
**Exam tip:** VOH must exceed VIH and VOL must stay below VIL for two devices to be compatible.

## Driving loads: gates, resistive loads and LEDs
- Fan-out is the number of gate inputs one output can drive within its current limits.
- Output current limits (sourcing/sinking) restrict resistive and LED loads.
- LED series resistor: R = (Vdd - Vf)/I.
**Example:** 5 V supply, Vf = 2 V, I = 10 mA → R = 300 Ω.
**Exam tip:** Check whether the gate sources or sinks current - it decides whether the LED is active-high or active-low.

## Verilog Part 1
- HDL abstraction: behavioural (what it does), dataflow (continuous assignments) and structural (instances).
- Modern design flow: specification → HDL → simulation → synthesis → implementation → verification.
- Verilog constructs: data types (wire for continuous nets, reg for procedural storage), the module with its port list, and operators (bitwise, logical, arithmetic, relational, reduction).
- A module declaration defines inputs, outputs and internal logic.
**Exam tip:** wire is driven by assign or a port; reg is assigned inside always blocks - mixing them is the classic beginner error.

## Quick self-check
1. What is the 2's complement range for 8 bits? - -128 to +127.
2. Which gates are universal? - NAND and NOR.
3. How are noise margins defined? - NMH = VOH - VIH and NML = VIL - VOL.
