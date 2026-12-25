# Digital Electronics (RAT205) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from logic expressions to circuits: combinational blocks such as adders, multiplexers and decoders, and the sequential building blocks - latches and flip-flops - that store state. It ends with conversions between flip-flop types.

## Adders and subtractors
- **Half adder:** adds two bits; S = A⊕B, C = AB.
- **Full adder:** adds three bits (A, B, C_in); S = A⊕B⊕C_in, C_out = AB + BC_in + AC_in.
- **Ripple carry adder:** cascades full adders; simple but the carry delay grows with bit width.
- **Carry look-ahead adder:** computes carries directly from generate (G = AB) and propagate (P = A⊕B) signals, giving faster operation.
- **Half/full subtractors:** difference D = A⊕B, borrow B_out = A'B for the half subtractor; a full subtractor includes the borrow input.

**Exam tip:** Remember the gate count and delay trade-off - ripple adders are slow, CLA adders are fast but need more logic.

## Code converters
- A code converter maps one code to another, e.g., binary to Gray, BCD to 7-segment, or BCD to excess-3.
- Design procedure: truth table → K-map minimisation → gate implementation.
- Binary to Gray: g_i = b_i ⊕ b_{i+1}; Gray to binary: b_i = g_i ⊕ b_{i+1} (from the MSB down).

## Multiplexers and demultiplexers
- **Multiplexer (MUX):** selects one of 2ⁿ data inputs using n select lines, Y = Σ m_i D_i. A 4:1 MUX implements any 2-variable function.
- **Demultiplexer (DEMUX):** routes one input to one of 2ⁿ outputs.
- A MUX can realise logic functions (use the function variables as select lines and constants 0/1 as data) and acts as a data selector in digital systems.
- A DEMUX with a decoder is the complement of a MUX.

## Decoders and encoders
- **Decoder:** n inputs to 2ⁿ outputs, exactly one active, e.g., 2-to-4 decoder; it converts binary code to one-hot.
- **Encoder:** the reverse, 2ⁿ inputs to n outputs; a priority encoder handles multiple simultaneous inputs by outputting the highest-priority index.
- Decoders implement minterms directly: an n-to-2ⁿ decoder plus OR gates realises any SOP expression.

## Latches and flip-flops
- **SR latch (NOR):** set-reset memory; S=1 sets Q, R=1 resets it; S=R=1 is invalid.
- **Gated/clocked SR latch:** enabled by a clock; still has the invalid state.
- **SR flip-flop:** edge-triggered version; J and K replace S and R to remove the invalid state (JK flip-flop: J=K=1 toggles).
- **D flip-flop:** Q follows D at the clock edge - the standard register element.
- **T flip-flop:** toggles when T=1; a JK with J=K=T.
- Flip-flops are edge-triggered; latches are level-sensitive.

## Master-slave JK flip-flop and flip-flop conversions
- A master-slave JK consists of two latches in cascade: the master responds on one clock level, the slave on the other, so the output changes only once per clock cycle and racing is avoided.
- Conversion procedure: write the target flip-flop's characteristic table, express the required inputs in terms of the target input and current Q, and minimise.
  - SR → JK uses S = JQ', R = KQ.
  - JK → D uses J = D, K = D'.
  - JK → T uses J = K = T.

## Quick self-check
1. Write the sum and carry of a full adder. - S = A⊕B⊕C_in; C_out = AB + BC_in + AC_in.
2. How many select lines does an 8:1 MUX need? - Three.
3. What is the difference between a latch and a flip-flop? - A latch is level-sensitive; a flip-flop is edge-triggered.
