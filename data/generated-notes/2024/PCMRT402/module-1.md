# Digital Electronics (PCMRT402) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Digital systems represent information with two voltage levels, so everything reduces to binary numbers and codes. This module covers number systems and base conversion, signed number representation and complements, BCD and other codes, and the basic elements of Verilog.

## Number systems and conversions
A number in base r is written with digits d and weights r^i:

  N = sum(d_i * r^i)

- **Binary (r = 2):** digits 0, 1.
- **Octal (r = 8):** groups of three binary bits.
- **Hexadecimal (r = 16):** digits 0-9 and A-F, groups of four bits.

**Base conversion:** divide repeatedly by the new base and collect remainders (least significant first) for the integer part; multiply the fraction by the new base and take the integer part each time. Binary to octal/hex is just grouping bits from the radix point.

**Arithmetic:** binary addition rules 0+0=0, 0+1=1, 1+1=10 (carry), 1+1+1=11; subtraction by borrowing; multiplication is shift-and-add.

## Signed representation and complements
- **Sign-magnitude:** leftmost bit is the sign, remainder the magnitude; two zeros (+0, -0).
- **1's complement:** invert all bits of the magnitude; range -(2^(n-1)-1) to +(2^(n-1)-1).
- **2's complement:** 1's complement plus 1; one representation of zero; range -2^(n-1) to 2^(n-1)-1.

The 2's complement is preferred because addition and subtraction use the same adder: A - B = A + (2's complement of B), discarding the final carry. Overflow occurs when two numbers of the same sign add to a result of the opposite sign.

**Fixed point** keeps the radix point at a fixed position; **floating point** stores sign, exponent and mantissa (e.g. IEEE 754 single precision: 1 sign, 8 exponent, 23 mantissa bits).

## Codes
- **BCD (8421):** each decimal digit coded in four bits; valid codes 0000-1001. BCD to binary: evaluate each digit's weight. Binary to BCD: repeated division by 10 or the double-dabble (shift-and-add-3) method.
- **Gray code:** only one bit changes between adjacent codes; used in encoders to avoid glitches. Binary to Gray: g = b XOR (b shifted right 1). Gray to binary: cumulative XOR from the MSB.
- **Excess-3:** BCD plus 3 (0011); self-complementing, useful for arithmetic.

## Verilog basics
- **Identifiers** - names starting with a letter or underscore; case-sensitive.
- **Data objects** - `wire` (a continuous connection, driven by `assign`), `reg` (holds a value inside `always`/`initial`), `integer`, `parameter`.
- **Scalar data types** - one bit each: 0, 1, x (unknown), z (high impedance); vectors are declared as `[3:0]`.
- **Operators** - bitwise `& | ^ ~`, logical `&& || !`, reduction `&a`, relational, shift `<< >>`, conditional `? :`, concatenation `{}`.

```verilog
module and2(input a, b, output y);
  assign y = a & b;
endmodule
```

**Exam tip:** Practise 2's complement subtraction and binary-Gray conversion - they are quick marks.

## Quick self-check
1. Range of an 8-bit 2's complement number? - -128 to +127.
2. How many bits change between adjacent Gray codes? - Exactly one.
3. Which Verilog object can be assigned in an `always` block? - A `reg`.
