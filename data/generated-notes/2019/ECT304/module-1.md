# VLSI Circuit Design (ECT304) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces VLSI design methodologies: Moore's law, ASIC types, SoCs and FPGAs, the ASIC and FPGA design flows, top-down and bottom-up approaches, and the split between logical and physical design.

## Moore's law and scaling
- **Moore's law:** the number of transistors per chip doubles roughly every two years (originally stated as every 18 months), driving integration up and cost per function down.
- Consequences: smaller feature sizes, lower energy per function and higher speed, but also greater design complexity, more leakage and rising mask costs.
- Design productivity lags transistor growth, which is why structured ASIC and FPGA approaches remain important.

## ASIC design styles
- **Full custom:** every transistor is designed and laid out by hand for maximum performance, area and power efficiency, at high design cost and long turnaround; used for critical blocks such as processors and memories.
- **Standard cell based (semi-custom):** a library of pre-designed cells is placed and routed automatically; a good balance of cost, performance and time.
- **Gate array based:** prefabricated transistor arrays with only the metal layers customised; low mask cost and fast turnaround, but lower utilisation and speed.
- **Structured ASIC** sits between the gate array and the standard cell.

## SoCs and FPGA devices
- **System-on-chip (SoC):** integrates processor cores, memory, peripherals, analog blocks and interconnect on one die; design reuse through IP cores is central, typically with bus-based interconnect such as AMBA.
- **FPGA:** field-programmable gate array with configurable logic blocks (LUTs, flip-flops), programmable interconnect, I/O blocks and embedded memories or DSP slices; SRAM-based, Flash-based or antifuse. It is reprogrammable and excellent for prototyping and low-volume products.

## ASIC and FPGA design flows
- **ASIC flow:** specification → RTL design → functional verification → synthesis → gate-level netlist → floorplanning → placement → clock tree synthesis → routing → parasitic extraction → static timing analysis → physical verification (DRC/LVS) → tape-out → fabrication → packaging and test.
- **FPGA flow:** specification → RTL → synthesis → implementation (map, place, route) → bitstream generation → configuration and debug.
- Differences: an ASIC has non-recurring engineering and mask costs but achieves high performance and low power; an FPGA has no mask cost and a fast time to market, with lower speed and higher power.

**Exam tip:** When asked to contrast the flows, mention masks and NRE versus reprogrammability.

## Design methodologies
- **Top-down:** start from the system specification, refine into blocks, RTL, gates and layout; good for complex designs and verification planning.
- **Bottom-up:** start from existing components and cells and build upward; good for reuse and library-based design.
- In practice the two are mixed ("meet in the middle").

## Logical and physical design
- **Logical design:** architecture, RTL coding, functional verification, synthesis, and timing and power analysis at gate level.
- **Physical design:** floorplanning, placement, clock tree synthesis, routing, extraction and physical verification, ending in the GDSII layout.

## Quick self-check
1. State Moore's law. — Transistor count per chip doubles about every two years.
2. Give one advantage and one disadvantage of an FPGA over an ASIC. — No mask cost and fast turnaround, but lower speed and higher power.
3. What is the output of the physical design stage? — The GDSII layout ready for tape-out.
