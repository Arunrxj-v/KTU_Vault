# Digital System Design (ECT312) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Programmable logic devices let a digital design be configured in hardware after manufacture. This module describes the families (PROM/PLA/PAL, CPLD, FPGA), their internal architecture, and two classic devices: the XC4000 FPGA and the Xilinx 9500 CPLD.

## Programmable logic families
- **PROM:** fixed AND array, programmable OR array; useful for lookup tables.
- **PLA (programmable logic array):** both AND and OR arrays programmable; flexible but slower.
- **PAL (programmable array logic):** programmable AND array, fixed OR array; simple and fast.

The AND array implements product terms (the sum-of-products form); the OR array sums them. Programmable links are fuses, anti-fuses, EEPROM cells or SRAM cells.

**Exam tip:** Compare by which array is programmable: PROM = OR, PAL = AND, PLA = both.

## CPLD architecture
A complex PLD contains several function blocks (macrocells with AND-OR arrays and flip-flops), a global interconnect matrix, and input/output blocks.
- **Function block:** product-term array feeding macrocells; each macrocell can be combinational or registered.
- **Programmable interconnect matrix:** routes signals between blocks.
- **I/O block:** buffers with tri-state, input registers and slew-rate control.

**Past KTU question:** Draw and explain the features of the architecture of the Xilinx 9500 CPLD family. Also explain the function block, input-output block and switch matrix architecture.

For the XC9500 family: it has fast function blocks (18 macrocells each), a switch matrix (FastCONNECT) for global routing, product-term allocators to share terms between macrocells, and I/O blocks with Schmitt-trigger inputs and output enables. Signals enter from the switch matrix; the function block's product-term array drives macrocells that feed the switch matrix or I/O blocks.

**Exam tip:** CPLDs are non-volatile, have predictable pin-to-pin delays, and suit wide combinational logic; FPGAs suit high logic capacity.

## FPGA architecture
An FPGA consists of an array of configurable logic blocks (CLBs), programmable routing, I/O blocks, and configuration memory (SRAM or flash).

Advantages of FPGA:
- Reconfigurable and rapid prototyping; short time to market.
- No mask cost, field upgrades possible.
- Massive parallelism and high density.
- Vendor IP libraries and soft processors.

Disadvantages: higher unit cost and power, lower speed than ASICs, configuration time.

**Past KTU question:** What are the advantages of FPGA?

## XC4000 family
The Xilinx XC4000 is an SRAM-based FPGA with:
- **CLB:** two 4-input function generators, two flip-flops, carry logic, and wide-function inputs. Each function generator is a 16×1 lookup table (LUT).
- **Programmable interconnect:** switch boxes and connection boxes with programmable switch points; hierarchical routing (local, long lines, global).
- **IOB:** input/output buffers with registers.
- **Power-on configuration** from external memory.

**Past KTU question:** Using sketches, describe the architecture of the XC4000 Configurable Logic Block (CLB). Describe the module architecture of the XC4000 FPGA family.

**Exam tip:** A 4-input LUT is a 16-bit memory holding the truth table of any function of four variables; CLBs combine LUTs, flip-flops and carry chains.

## Design flow
RTL entry (VHDL/Verilog) → synthesis → technology mapping → place and route → bitstream generation → configuration and testing. Timing analysis and simulation verify the design before programming.

## Quick self-check
1. Which array is programmable in a PAL?
   A: The AND array (the OR array is fixed).
2. What is the core of an FPGA logic block?
   A: Lookup tables (LUTs) plus flip-flops and carry logic.
3. Give two advantages of FPGAs.
   A: Reconfigurability/rapid prototyping and no mask cost, with field upgrades possible.
