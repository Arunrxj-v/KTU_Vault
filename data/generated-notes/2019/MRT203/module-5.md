# Analog And Digital Electronics (MRT203) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
The digital half of the course starts from logic gates and Boolean algebra, then builds combinational blocks (adders, encoders, multiplexers) and sequential blocks (flip-flops, counters). The key theme is designing with truth tables, simplification and state.

## Logic gates and universal gates
**Past KTU question:** State the reason behind calling NAND and NOR gates universal gates.

**Past KTU question:** Compare NAND, NOR and EX-OR gates with their truth tables.

- **NAND** and **NOR** are called universal because any Boolean function - including NOT, AND, OR - can be built from either one alone: A·B = (A NAND B) NAND (A NAND B); A + B = (A NOR B) NOR (A NOR B); NOT A = A NAND A = A NOR A.
- Truth tables (2 inputs):

| A | B | NAND | NOR | XOR |
|---|---|---|---|---|
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 0 |

- NAND is an AND followed by inversion; NOR is OR followed by inversion; XOR is 1 when the inputs differ (A′B + AB′).

## Boolean algebra and minimisation
**Past KTU question:** State and prove De Morgan's theorem.

**Past KTU question:** Minimize the following function using K map f-Σm(0,2,6,10,11,12,13)+d(3,4,5,14,15)

**Past KTU question:** Compare K map and tabular methods of minimization.

**Past KTU question:** Implement the following function with MUX F(a,b,c)-Σm(1,3,5,6)

- **De Morgan:** (A + B)′ = A′·B′ and (A·B)′ = A′ + B′. Prove by truth table: both sides match for all four input combinations.
- **K-map:** for the given function, groups {0,2,4,6} → A′D′, {4,5,12,13} → BC′, {10,11,14,15} → AB, so **F = A′D′ + BC′ + AB**.
- **K-map vs tabular (Quine-McCluskey):** K-map is visual and fast for ≤ 4-5 variables but error-prone; tabular is systematic, suitable for computer implementation and many variables, but lengthy.
- **MUX implementation** of F(a,b,c) = Σm(1,3,5,6): use a 4:1 MUX with select lines a, b; then D0 = c (m1), D1 = c (m3), D2 = c (m5), D3 = c′ (m6). For larger functions, use an 8:1 MUX with select a,b,c and tie data inputs to 0 or 1.

## Combinational building blocks
**Past KTU question:** Show how an octal number is encoded into a 3-bit binary code using an encoder. Explain with diagram and truth table.

**Past KTU question:** Draw the circuit of a Half Adder and explain how it performs addition of two bits. Explain how a full adder can be constructed using only NAND gates.

**Past KTU question:** Design a 4-bit binary to gray code converter.

- **Octal-to-binary encoder:** 8 input lines (one active at a time) → 3 outputs. Output bit Y2 = I4+I5+I6+I7, Y1 = I2+I3+I6+I7, Y0 = I1+I3+I5+I7 - three OR gates. A priority encoder resolves multiple simultaneous inputs.
- **Half adder:** inputs A, B; **Sum = A⊕B**, **Carry = A·B**. Circuit: one XOR gate and one AND gate.
- **Full adder with NAND:** Sum = A⊕B⊕Cin; Carry = AB + Cin(A⊕B). Using XOR built from 4 NANDs each, the complete adder takes 9 NAND gates. Timing: carry settles after fewer gate delays than sum; the worst case is when a carry ripples through all bits, so the critical path determines the maximum clock rate.
- **Binary to gray (4-bit):** G3 = B3; G2 = B3⊕B2; G1 = B2⊕B1; G0 = B1⊕B0 - three XOR gates. Gray code changes one bit between adjacent values, reducing transition errors.

## Flip-flops
**Past KTU question:** Discuss in detail about different flipflops in digital circuits.

**Past KTU question:** With logic diagram and truth table explain the working of JK flipflop.

- A flip-flop is a bistable memory element storing one bit. Types: **SR latch** (set/reset, race or invalid state when both inputs are 1), **JK** (fixes the SR invalid state - J=K=1 toggles), **D** (output = input, used in registers), **T** (toggles when T=1).
- JK truth table: J=0,K=0 hold; J=1,K=0 set; J=0,K=1 reset; J=1,K=1 toggle.
- The **race-around** problem occurs in level-triggered JK when J=K=1 and the clock pulse is wide, so the output toggles many times; solved by **edge-triggered** or **master-slave** designs.

## Counters
**Past KTU question:** Distinguish between synchronous and asynchronous circuits.

**Past KTU question:** Compare synchronous counter with asynchronous counter.

**Past KTU question:** Design a 3 bit ripple counter.

**Past KTU question:** Discuss on twisted ring counter.

**Past KTU question:** Design 3-bit synchronous up counter using JK Flip flops.

- **Synchronous vs asynchronous:** in synchronous circuits all flip-flops share one clock (fast, glitch-free, more logic); in asynchronous circuits each stage is clocked by the previous output (ripple delays accumulate, simpler, slower).
- **3-bit ripple counter:** three JK flip-flops in toggle mode (J=K=1), each clocked by the previous Q; output sequence 000→001→...→111→000, modulus 8. Propagation delay = 3 × t_pd.
- **Twisted ring (Johnson) counter:** a shift register with the inverted last output fed to the first input. With N flip-flops it cycles through **2N states** (e.g., 4 FFs → 8 states, 5 FFs → decade counter). Advantages: simple, good for even-number division, easy decoding.
- **3-bit synchronous up counter using JK:** common clock; J0 = K0 = 1, J1 = K1 = Q0, J2 = K2 = Q0·Q1. Each stage toggles only when all lower bits are 1, giving 000→001→010→...→111→000 without ripple delay.

**Exam tip:** In counter design questions, always derive the excitation table for JK (0→0: J=0,X; 0→1: J=1,X; 1→0: X=K=1; 1→1: X=K=0), then write the J/K expressions - that is where the marks are.

## Quick self-check
1. **Why are NAND and NOR universal?** - Any logic function can be realised using either gate alone.
2. **Minimised result of the K-map example?** - F = A′D′ + BC′ + AB.
3. **How many states does a 4-bit Johnson counter have?** - 2N = 8 states.
