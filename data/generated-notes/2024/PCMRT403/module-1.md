# Computer Architecture and Microcontroller (PCMRT403) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces how a computer represents numbers and executes instructions. It covers binary multiplication and division algorithms, fixed and floating-point formats, the functional units and bus structure of a processor, the Von Neumann and Harvard models, CISC and RISC philosophies, and the register set and instruction cycle.

## Binary multiplication and division algorithms
**Multiplication (shift-and-add):** for each multiplier bit from LSB, add the multiplicand shifted appropriately to a partial-product register. An n-bit x n-bit product needs 2n bits.

**Booth's algorithm** handles signed numbers in 2's complement and skips runs of 1s. It examines pairs of multiplier bits (Q0, Q-1):
- 01 - add multiplicand
- 10 - subtract multiplicand
- 00 or 11 - no operation

then arithmetic shift right. It is faster when the multiplier has long runs of identical bits.

**Division:**
- **Restoring:** shift the remainder left, subtract the divisor; if negative, restore by adding it back and set quotient bit 0, otherwise set 1.
- **Non-restoring:** if the remainder is positive, subtract; if negative, add. The final remainder is corrected by adding the divisor if it is negative.

## Fixed and floating point representation
**Fixed point** assumes the radix point at a fixed place: integer or fractional formats with a limited range but simple arithmetic.

**Floating point** represents a number as (-1)^S x 1.M x 2^(E-bias), giving a huge range with relative precision. IEEE 754 single precision is 32 bits: 1 sign, 8 biased exponent (bias 127), 23 fraction bits; double precision is 64 bits. Special values: exponent all zeros = zero/denormal, all ones = infinity (fraction 0) or NaN.

## Functional units and buses
A computer has:
- **ALU** - arithmetic and logic operations.
- **Control unit** - decodes instructions and generates control signals.
- **Registers** - fast temporary storage.
- **Memory** - instruction and data storage.
- **I/O units** - interfaces to peripherals.

The **system bus** consists of the **address bus** (one-way, selects a location - width sets addressable space), the **data bus** (bidirectional, width sets word size) and the **control bus** (read/write, clock, interrupt, reset).

## Von Neumann vs Harvard; CISC vs RISC
- **Von Neumann:** one memory for instructions and data sharing a bus - simple but subject to the von Neumann bottleneck (fetch and data access contend).
- **Harvard:** separate instruction and data memories and buses - allows simultaneous fetch and operand access, used in most microcontrollers.
- **CISC:** many complex instructions, variable length, microcoded control, few registers - compact code, more work per instruction.
- **RISC:** a small, simple instruction set, fixed length, load-store architecture, many registers, pipelining and hardwired control.

## Register set and processor operation
Registers include the **program counter (PC)** holding the next instruction address, the **instruction register**, the **accumulator**, the **stack pointer (SP)**, the **status/flag register** (zero, carry, sign, overflow) and **general-purpose registers**.

**Instruction cycle:** fetch (PC -> memory -> IR), decode (determine operation and operands), execute (ALU or memory access), each timed by the clock. **Instruction sequencing** is micro-operation based: transfer, decode, execute with the data path (ALU, registers, buses) selected by control signals. Timing is synchronous: each step fits into one or more clock periods.

**Exam tip:** Know Booth's recoding table and the IEEE 754 field split - both are common numerical questions.

## Quick self-check
1. Booth operation for multiplier bits 10? - Subtract the multiplicand.
2. Address bus width 32 bits means what maximum space? - 2^32 bytes = 4 GB.
3. Which architecture uses separate instruction and data memory? - Harvard.
