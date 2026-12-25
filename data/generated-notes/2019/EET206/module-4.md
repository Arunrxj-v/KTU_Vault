# Digital Electronics (EET206) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module connects sequential logic to system-level design: state machines (Moore and Mealy), data conversion between analog and digital domains (DAC and ADC), and an introduction to hardware description in Verilog.

## State machines and state transition diagrams
A state machine is a clocked system with a finite set of states, inputs and outputs. A state diagram shows circles (states) and arrows labelled input/output.
- Moore machine: output depends only on the present state.
- Mealy machine: output depends on present state and input, so it reacts within the same clock window and usually needs fewer states.
- Design: state diagram -> state table -> assign codes -> flip-flop excitation -> excitation equations -> logic implementation.
**Exam tip:** Be ready to convert a Moore machine to an equivalent Mealy machine and vice versa.

## Digital-to-analog converters
- Weighted-resistor type: binary-weighted resistors in a summing amplifier; output Vout = -Vref * (b3/8 + b2/4 + b1/2 + b0) for 4 bits. Simple but needs wide resistor ratios and accurate values.
- R-2R ladder: only two resistor values, easy to fabricate on ICs; each bit switches a ladder node to Vref or ground and the op-amp sums the scaled currents. Better accuracy and matching.
- Specifications: resolution (LSB size), linearity, settling time, monotonicity.

## Analog-to-digital converters
- Flash type: a comparator against every threshold simultaneously; fastest (1 conversion per clock) but needs 2^n - 1 comparators for n bits, so expensive at high resolution.
- Successive approximation: comparator plus a DAC that tests bits from MSB down (binary search), n clocks per conversion - a good speed/resolution trade-off.
- Sampling theorem: fs > 2 fmax to avoid aliasing; usually a sample-and-hold precedes the converter.
- Specifications: resolution, conversion time, accuracy, quantisation error (max +/- 1/2 LSB).

## Introduction to Verilog
- Hardware description language for modelling and synthesis.
- Basic constructs: `module`/`endmodule`, `input`, `output`, `wire`, `assign`.
- Example AND: `assign y = a & b;`
- XOR: `assign y = a ^ b;`
- Half adder: `assign s = a ^ b; assign c = a & b;`
- Full adder: `assign s = a ^ b ^ cin; assign cout = (a & b) | (cin & (a ^ b));`
- Verilog describes hardware, so statements execute concurrently, unlike a sequential program.
**Exam tip:** Write synthesizable dataflow code for gate circuits and know the difference between `assign` (continuous) and an `always` block (procedural).

## Quick self-check
1. Which ADC is fastest? - Flash type.
2. What is quantisation error? - The maximum uncertainty of +/- half an LSB due to discretisation.
3. In a Moore machine, what determines the output? - Only the present state.
