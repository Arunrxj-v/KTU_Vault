# Digital Electronics (PCMRT402) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Combinational circuits produce outputs that depend only on the present inputs - no memory. This module builds them from logic gates: adders and subtractors, multiplexers and demultiplexers, encoders and decoders, the BCD adder, and Verilog modelling at gate level.

## Combinational vs sequential
- **Combinational:** output = f(current inputs). Examples: adder, MUX, decoder. No clock, no memory.
- **Sequential:** output depends on present input and past state (stored in flip-flops). Examples: counter, register. Needs a clock or memory element.

## Adders and subtractors
**Half adder** adds two bits: S = A XOR B, C = AB. It cannot accept a carry-in.

**Full adder** adds three bits (A, B, Cin):

  S = A XOR B XOR Cin
  Cout = AB + B Cin + A Cin

A full adder can be made from two half adders plus an OR gate. An n-bit ripple carry adder chains n full adders, but the carry delay limits speed (carry look-ahead fixes this).

**Half subtractor:** D = A XOR B, borrow = A'B.
**Full subtractor:** D = A XOR B XOR Bin, Bout = A'B + A'Bin + B Bin.

## Multiplexers and demultiplexers
A **multiplexer** selects one of 2^n inputs using n select lines. A 4:1 MUX needs 4 data inputs, 2 select lines and one output; 8:1 needs 8 data and 3 selects; 16:1 needs 16 data and 4 selects. It can implement any function by tying the data inputs to 0 or 1 (or to variables) according to the truth table.

**IC 74151** is an 8:1 MUX with active-low enable and complementary outputs (Y and Y'). To implement f(A,B,C) = Sigma m(...), connect A, B, C to select inputs S2, S1, S0 and tie each data input Di to 1 if minterm i is in the function, else 0.

A **demultiplexer** routes one input to one of 2^n outputs: 1:4, 1:8, 1:16. It is the reverse of a MUX and acts as a decoder when the data input is held at 1.

## Encoders and decoders
- **Encoder (4:2, 8:3):** converts one active input line into a binary code. Priority encoders resolve simultaneous inputs.
- **Decoder (2:4, 3:8):** converts a binary code into one active output line; with an enable input it is also used to implement minterms (each output = one minterm). A 3:8 decoder plus an OR gate realises any 3-variable function.

## BCD adder
Add two BCD digits with a 4-bit binary adder. If the 4-bit sum exceeds 9 (S3 S2 + S3 S1, i.e. carry-out = 1 or sum > 1001), add 0110 to correct the result and pass the carry to the next digit:

  correction = Cout + S3 S2 + S3 S1

This works because the binary adder has 16 states but BCD uses only 10, so six states must be skipped.

## Verilog gate-level modelling
Gate primitives: `and`, `or`, `not`, `nand`, `nor`, `xor`, `xnor` with an optional instance name and gate delay.

```verilog
module mux4(input [3:0] d, input [1:0] s, output y);
  wire n0, n1, w0, w1, w2, w3;
  not (n0, s[0]), (n1, s[1]);
  and (w0, d[0], n1, n0), (w1, d[1], n1, s[0]),
      (w2, d[2], s[1], n0), (w3, d[3], s[1], s[0]);
  or  (y, w0, w1, w2, w3);
endmodule
```

Use a testbench with `initial` stimulus blocks to simulate; gate-level designs are most faithful but verbose, so dataflow (`assign`) or behavioural (`always`) styles are used for larger circuits.

**Exam tip:** Implementing a Boolean function with a MUX or decoder is a standard 9-mark question - show the truth table first.

## Quick self-check
1. Sum expression of a full adder? - S = A XOR B XOR Cin.
2. A 16:1 MUX has how many select lines? - Four.
3. When must a BCD adder add 0110? - When the binary sum exceeds 9 or carry-out is 1.
