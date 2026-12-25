# FPGA BASED SYSTEM DESIGN (ECT393) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies Verilog to real circuits: combinational blocks (adders, multipliers, comparators), sequential blocks (flip-flops, shift registers, counters, FIFOs, RAM, LFSR, CRC), each realizable in behavioural, data-flow or structural style.

## Modelling Combinational Circuits
- Three styles: behavioural (always with if/case), data-flow (assign expressions) and structural (gate/primitive instances).
- Example - 2:1 multiplexer: `assign y = s ? b : a;` (data-flow) or `always @(*) y = s ? b : a;` (behavioural).
- Use `always @(*)` and blocking assignments for combinational logic to avoid latches (every branch must assign every output).
- **Exam tip:** the three styles for the same circuit is a standard comparison question.

## Adders
- Half adder: sum = a ⊕ b; carry = a·b.
- Full adder: sum = a ⊕ b ⊕ c_in; carry = a·b + c_in(a ⊕ b).
- Ripple-carry adder: chain n full adders - delay grows with n.
- Carry-lookahead adder: generate g_i = a_i b_i, propagate p_i = a_i ⊕ b_i, so c_{i+1} = g_i + p_i c_i - faster, more area.
- Verilog behavioural: `assign {cout, sum} = a + b + cin;`.

## Multipliers
- Array multiplier: partial products ANDed then added with shifted full adders - combinational, area grows with bit width.
- Shift-and-add multiplier: sequential version using accumulator and shift register over n clock cycles.
- Verilog: `assign p = a * b;` infers a multiplier (synthesized to DSP blocks or logic).
- Booth encoding reduces partial products for signed numbers.

## Comparators
- Equality: y = (a == b), which synthesizes as XNOR-reduction AND.
- Magnitude: compute a − b and use the sign/borrow, or compare bit-by-bit from the MSB (lexicographic).
- Verilog: `assign gt = (a > b); assign eq = (a == b);`.

## Flip-Flops
- D flip-flop: `always @(posedge clk) q <= d;`.
- With asynchronous reset: `always @(posedge clk or posedge rst) if (rst) q <= 0; else q <= d;`.
- With synchronous reset the reset appears only in the body, not the sensitivity list.
- JK, T and SR behaviour can be coded with case statements.

## Shift Register
- Serial-in/serial-out or serial-in/parallel-out using concatenation: `q <= {q[6:0], d_in};` for a left shift of an 8-bit register.
- Universal shift register supports left, right, load and hold.

## Counter
- Modulo-N up counter: `always @(posedge clk) if (en) q <= (q == N−1) ? 0 : q + 1;`.
- Up/down counters select direction; ring and Johnson counters are shift-register variants.

## Synchronous and Asynchronous FIFO
- FIFO: first-in first-out buffer with write/read pointers and full/empty flags.
- Synchronous FIFO: one clock for both ports; full when write pointer catches read pointer, empty when equal (distinguished by an extra bit or counter).
- Asynchronous FIFO: separate write and read clocks; pointers are passed through Gray code and synchronized (two flip-flops) to avoid metastability.
- Applications: rate matching, data buffering between clock domains.

## Single-Port and Dual-Port RAM
- Single-port RAM: one address port shared by read and write (one operation per cycle).
- Dual-port RAM: two independent ports (true dual-port enables simultaneous read/write; simple dual-port has one read and one write port).
- Verilog inference: `reg [7:0] mem [0:255]; always @(posedge clk) if (we) mem[addr] <= din; assign dout = mem[addr];`.

## Pseudo Random LFSR
- Linear feedback shift register: shifts the register and feeds back an XOR of selected taps.
- A maximal-length n-bit LFSR cycles through 2ⁿ − 1 states (all except all-zero).
- Fibonacci (external XOR) or Galois (internal XOR) configurations; taps correspond to a primitive polynomial.
- Uses: PRBS test patterns, scrambling, built-in self-test.

## Cyclic Redundancy Check (CRC)
- Computes the remainder of a polynomial division of the data by a generator polynomial (XOR instead of subtraction).
- Bit-serial LFSR implementation: shift data and feedback the XOR of the MSB with the data bit.
- The receiver recomputes the CRC; a zero remainder indicates no detected error.
- Common polynomials: CRC-8, CRC-16 (x¹⁶ + x¹⁵ + x² + 1), CRC-32.
- **Exam tip:** trace an LFSR or CRC for a few input bits - examiners test the state table.

## Quick self-check
1. Write a D flip-flop with asynchronous reset. - `always @(posedge clk or posedge rst) if (rst) q <= 0; else q <= d;`
2. Why must an asynchronous FIFO use Gray-coded pointers? - Only one bit changes per increment, so a synchronized value never shows an invalid combination.
3. What is the period of a maximal 4-bit LFSR? - 2⁴ − 1 = 15 states.
