# Microprocessor And Embedded Systems (MRT206) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
A microprocessor is useless without memory and input/output devices. This module explains how the 8085 is connected to memory and peripherals - address decoding, I/O mapping, the 8255 programmable peripheral interface and a seven-segment display example.

## Memory interfacing
**Past KTU question:** Write short notes on memory and I/O interfacing.

- Memory chips (EPROM/EEPROM for code, SRAM for data) are connected to the address bus, data bus and control signals (RD, WR, IO/M).
- **Address decoding** generates the chip-select (CS) signal when the chip's address range is on the bus. Common methods: simple NAND/OR gates comparing upper address lines, or a decoder such as the 74LS138 for multiple chips.
- A memory map assigns each chip a unique range, e.g. EPROM 0000H-1FFFH, RAM 2000H-3FFFH. Overlap or unused ranges must be avoided.
- Timing constraints: memory access time must be less than the CPU's read cycle; otherwise WAIT states are inserted (READY signal).

## I/O interfacing
- **I/O-mapped I/O:** separate address space, accessed with IN/OUT instructions; uses 8-bit port addresses (256 ports), controlled by IO/M = 1.
- **Memory-mapped I/O:** peripherals occupy memory addresses and are accessed with LDA/STA/MOV M; larger address space, but consumes memory.
- **8255 PPI** (Programmable Peripheral Interface): three 8-bit ports A, B, C (C can split into two 4-bit halves), a control register, addressed via A0/A1 and CS.

## 8255 operating modes
**Past KTU question:** What are the basic modes of operation on 8255?

- **Mode 0 - simple I/O:** ports A, B and C used as independent input or output latches; no handshaking.
- **Mode 1 - strobed I/O:** ports A and/or B transfer data with handshake signals (STB, IBF, OBF, INTR); port C provides the handshake lines.
- **Mode 2 - bidirectional bus I/O:** port A works as a bidirectional handshake port; port B can still use mode 0 or 1.
- Mode is selected by writing a control word to the control register (bit 7 = 1 for mode-set).

## Seven-segment LED interfacing
**Past KTU question:** With a neat diagram, explain how a seven segment LED display is interfaced with an 8085 microprocessor.

- A seven-segment display has segments a-g plus decimal point; **common-anode** (segment on when driven low) or **common-cathode** (on when driven high).
- Interface options: (1) an 8-bit output port (e.g. 8255 port A) directly driving each segment through current-limiting resistors; (2) a BCD-to-seven-segment decoder (7447 for common anode, 7448 for common cathode) between the port and the display.
- Segment code for, say, digit 0 with common cathode is 3FH (a,b,c,d,e,f on).
- **Multiplexing:** for multiple digits, share the segment lines and select each digit's common line in turn from another port, refreshing fast enough (> 50 Hz) that persistence of vision shows all digits.
- The 8085 program writes the code table entry for each digit to the port; a delay sets the display time.

**Exam tip:** Draw the 8085 - 8255 - resistors - display connections, give the segment code table for digits 0-9, and mention multiplexing for multi-digit displays.

## Quick self-check
1. **Why is address decoding needed?** - To activate only the chip whose address range is present on the bus.
2. **Which 8255 mode is bidirectional?** - Mode 2 (port A only).
3. **How is digit multiplexing achieved?** - Segment data is shared; each digit's common terminal is enabled in turn at a refresh rate above ~50 Hz.
