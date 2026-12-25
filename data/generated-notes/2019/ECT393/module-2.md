# FPGA BASED SYSTEM DESIGN (ECT393) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module explains what an FPGA is internally: the architectural choices, the configuration technologies (antifuse, SRAM, EPROM), the logic cell, the interconnect network and the I/O pad, with emphasis on Xilinx devices.

## FPGA Architectural Options
- An FPGA is a field-programmable device: an array of configurable logic blocks (CLBs) surrounded by programmable interconnect and I/O blocks.
- The configuration is held in memory cells or programmed links; the design is downloaded by the user.
- Architecture options differ in logic granularity, routing resources, embedded memory/DSP blocks and configuration technology.
- FPGA sits between CPLD (coarse, small) and ASIC (fully custom) in density, cost and flexibility.

## Coarse-Grained vs Fine-Grained
- Fine-grained: small logic units (transistors, gates or small LUTs) - high flexibility but more routing overhead.
- Coarse-grained: larger functional blocks (wide LUTs, ALUs, memory) - efficient for datapath and arithmetic but less flexible at bit level.
- Modern FPGAs mix both: LUT-based fine logic plus coarse blocks such as multipliers, BRAM and DSP slices.

## Vendor-Specific Issues (Xilinx Emphasis)
- Xilinx (now AMD) families: Spartan (low cost), Artix (low power), Kintex (mid-range), Virtex (high performance), Zynq (FPGA + ARM processor).
- Design flow: HDL entry → synthesis → implementation (map, place, route) → bitstream generation → configuration.
- Vendor primitives and constraints (IOSTANDARD, clock constraints) tie designs to a specific family.

## Antifuse, SRAM and EPROM Based FPGAs
- SRAM-based: configuration held in static RAM cells - volatile, must be loaded at power-up, but infinitely reprogrammable; dominates the market (Xilinx, Intel/Altera).
- Antifuse-based: a program element changes from open to short when programmed - one-time programmable, non-volatile, very robust and radiation tolerant but not reprogrammable (e.g. Actel/Microchip).
- EPROM/EEPROM/Flash-based: non-volatile, reprogrammable, moderate area; suitable where configuration must persist without power.
- **Exam tip:** compare the three technologies in a table (volatility, reprogrammability, area, use case).

## FPGA Logic Cells
- A logic cell typically contains a look-up table (LUT), a flip-flop, multiplexers and carry logic.
- LUT: an n-input LUT is a 2ⁿ×1 memory that can implement any Boolean function of its n inputs (4-input in older families, 6-input in newer Xilinx).
- Example: a 2-input AND is stored as the truth table 1000 (depending on order) in a 2-LUT.
- Carry chains and dedicated multiplexers accelerate arithmetic and wide functions.
- Flip-flops can be configured as D, T, JK-like or edge-triggered/level-sensitive with set/reset.

## Interconnection Network
- Programmable routing connects CLBs: routing channels, switch boxes and connection boxes driven by programmable switch matrices.
- Routing typically dominates delay and area - a large fraction of the FPGA is interconnect.
- Segmented and hierarchical routing structures balance speed and flexibility.
- Clock networks are dedicated for low-skew distribution.

## I/O Pad
- The I/O block buffers and protects external pins: input buffer, output buffer, tri-state control, registers, and programmable drive strength.
- Supports standards such as LVCMOS, LVDS, SSTL through selectable IOSTANDARD settings.
- ESD protection and slew-rate control are built in.
- **Exam tip:** sketch the FPGA floor plan (CLB array + interconnect + IOBs) and label it.

## Quick self-check
1. Why is SRAM-based FPGA configuration volatile? - The configuration bits are stored in SRAM cells that lose their content when power is removed.
2. What can a 4-input LUT implement? - Any Boolean function of its 4 inputs (16 stored truth-table bits).
3. Which FPGA technology is one-time programmable? - Antifuse-based FPGAs.
