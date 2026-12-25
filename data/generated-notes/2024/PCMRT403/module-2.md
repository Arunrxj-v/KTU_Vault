# Computer Architecture and Microcontroller (PCMRT403) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
A microcontroller is a complete computer on one chip - CPU, memory, timers, interrupts and I/O ports - used for embedded control. This module studies the 8051: its architecture, registers, memory map, ports, timers and interrupts, followed by assembly language programming and simple interfacing.

## Microcontrollers and embedded processors
A **microprocessor** is only a CPU and needs external memory, I/O and support chips. A **microcontroller** integrates the CPU with RAM, ROM/Flash, timers, serial ports and I/O on one chip, optimised for dedicated embedded control: lower cost, small size, deterministic I/O. An **embedded processor** is a processor core inside an embedded system, often with an ARM or RISC-V core running an OS.

## 8051 architecture
The classic Intel 8051 is an 8-bit Harvard-architecture microcontroller with a 12 MHz maximum clock (typically 12 clocks per machine cycle in the original device).
- **8-bit CPU** with ALU, accumulator A and B register.
- **4 KB internal ROM** (code memory), **128 bytes RAM** (data memory).
- **Two 16-bit timers/counters**, five interrupt sources, four 8-bit I/O ports (P0-P3), a full-duplex UART.
- **40-pin DIP**: P0 (AD0-AD7), P1, P2 (A8-A15), P3 (serial, interrupts, timers), ALE, PSEN, EA, RST, XTAL1/2, Vcc (pin 40), GND (pin 20).
- Port 0 needs external pull-ups; port 3 pins have alternate functions (TXD, RXD, INT0/1, T0/1, WR, RD).

## Registers and internal memory
- **A** - accumulator, arithmetic and data moves.
- **B** - multiplication/division partner.
- **PSW** - flags: CY, AC, F0, RS1, RS0 (register bank select), OV, P (parity).
- **SP** - stack pointer, initialised to 07H so the stack starts at 08H.
- **DPTR** - data pointer (DPL, DPH) for external memory.
- **PC** - 16-bit program counter.

**RAM map (128 bytes):** 00-1FH four register banks (R0-R7, selected by RS0/RS1); 20-2FH bit-addressable area (16 bytes = 128 bits); 30-7FH general scratch and stack. Special function registers occupy 80H-FFH and are addressed separately (direct addressing).

## Timers and interrupts
**Timers:** TMOD (mode and gate bits) and TCON (start, overflow flags). Timer 0 and 1 each have four modes: mode 0 (13-bit), mode 1 (16-bit), mode 2 (8-bit auto-reload for baud rates), mode 3 (split timer 0). They count machine cycles or external pulses (counter mode).

**Interrupts:** sources are external INT0/INT1, Timer 0/1 overflow, and serial (RI/TI). Enables in IE (EA global), priorities in IP. Vectors: INT0 0003H, T0 000BH, INT1 0013H, T1 001BH, serial 0023H. The 8051 saves the PC on the stack and jumps to the vector.

## Addressing modes
- Immediate: MOV A, #45H
- Register: MOV A, R0
- Direct: MOV A, 30H
- Indirect: MOV A, @R0 (also @DPTR)
- Indexed: MOVC A, @A+DPTR
- Relative: SJMP, DJNZ (for branch)
- Bit: SETB P1.0

## Assembly programming examples
```asm
; blink an LED on P1.0
LOOP: CPL  P1.0
      ACALL DELAY
      SJMP LOOP

DELAY: MOV R1, #200
D1:   MOV R2, #250
D2:   DJNZ R2, D2
      DJNZ R1, D1
      RET
```

**LED interfacing:** connect the LED with a series resistor (e.g. 330 ohm) to a port pin; with a sink configuration, a logic 0 turns it on, or use a transistor driver for high current.

**Seven-segment display:** common anode or common cathode, seven segments a-g plus DP. Drive with a current-limiting resistor per segment; a common-cathode display lights when the port bit is 1. Display digits by looking up the segment code table (e.g. 0 = 3FH for common cathode) in ROM using MOVC.

```asm
MOV DPTR, #SEGTAB
MOV A, #5
MOVC A, @A+DPTR
MOV P1, A
```

**Exam tip:** Learn the PSW bit layout, timer modes and interrupt vectors - typical 2-3 mark questions.

## Quick self-check
1. Why does port 0 need external pull-ups? - Its pins are open-drain when used as I/O, so they can sink but not source current.
2. Which timer mode auto-reloads and is used for baud rate generation? - Mode 2 (8-bit auto-reload).
3. Where does the stack begin after reset? - At 08H, because SP is initialised to 07H.
