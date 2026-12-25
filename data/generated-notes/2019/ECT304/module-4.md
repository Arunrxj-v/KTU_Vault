# VLSI Circuit Design (ECT304) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers pass-transistor and transmission-gate logic, dynamic logic including domino and NP domino, and the design of bistable elements and memories: latches, flip-flops, ROM, SRAM and DRAM.

## Pass-transistor logic
- An NMOS pass transistor transmits a strong 0 but a weak 1 (VDD − V_T); a PMOS passes a strong 1 but a weak 0.
- Functions can be built compactly: a 2:1 multiplexer uses two pass transistors and an inverter.
- Limitations: threshold drop, no isolation between input and output, charge sharing, and level restoration needed at the output.

## Transmission gate logic
- A transmission gate (TG) is an NMOS and a PMOS in parallel, driven by complementary control signals; it passes both 0 and 1 fully.
- Used in multiplexers, XOR/XNOR, latches and adders.
- Design points: generate the control signals carefully, remember that series TGs add delay, and avoid floating nodes.

## Dynamic logic
- **Precharge:** clock low, output precharged to VDD through the PMOS.
- **Evaluation:** clock high, PMOS off, NMOS PDN conditionally discharges the output.
- Advantages: fewer transistors, faster, no static power for a given function. Issues: charge sharing, leakage, clock-driven dynamic power, and a floating low output.
- **Domino logic:** a static inverter follows the dynamic gate, so outputs are monotonic (0 → 1) and gates can be cascaded; all gates precharge low and evaluate high.
- **NP domino:** alternating n-logic and p-logic domino stages for higher speed, with careful clocking to prevent races.
- Dynamic NAND and NOR gates use series and parallel NMOS in the PDN.

**Exam tip:** Explain charge sharing with the relation ΔV = C_in·VDD/(C_out + C_in), and why the domino inverter is needed.

## Sequential logic
- **Bistability:** two cross-coupled inverters hold either state because the loop gain exceeds 1 in the middle of the transfer characteristic.
- **CMOS D latch:** a transmission gate (or tri-state inverter) samples D when the enable is high, and a feedback inverter holds the value when the latch is closed.
- **Edge-triggered flip-flop:** two latches in master–slave form; one samples on one edge, the other on the opposite level. Setup, hold and clock-to-Q times matter.

## ROM
- **4x4 MOS ROM cell arrays:** a NOR-type array has grounded NMOS devices with a bit line pulled up, and a programmed cell discharges it; a NAND-type array has series cells between bit and ground. Data is stored by the presence or absence of a transistor (or by implant/contact programming).
- Reading requires address decoding, precharge and sense amplifiers.

## SRAM and DRAM
- **6T CMOS SRAM cell:** two access transistors, cross-coupled inverters (two pull-up PMOS and two pull-down NMOS). Read is non-destructive but disturbs the cell; write requires overpowering the inverter. The cell ratio and pull-up ratio determine stability.
- **DRAM:** stores charge on a capacitor and needs refresh.
  - **3-transistor DRAM cell:** one storage node with a read transistor, a write transistor and a read-access transistor; separate read/write lines; robust but large.
  - **1-transistor DRAM cell:** one access transistor and one capacitor; the smallest cell, but destructive read and refresh are required, and the storage capacitance must exceed the bit-line capacitance for a readable signal.

## Quick self-check
1. Why is a transmission gate better than a single NMOS pass transistor? — It passes both 0 and 1 without threshold loss.
2. What problem does domino logic solve? — Cascading of dynamic gates by making outputs monotonic.
3. Name the transistors in a 6T SRAM cell. — Two access transistors, two pull-up PMOS and two pull-down NMOS.
