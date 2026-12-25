# Microprocessors And Microcontrollers (CST307) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module studies three programmable peripheral chips that make the 8086 useful in real systems: the 8255 parallel port, the 8254 interval timer and the 8257 DMA controller. For each, the architecture, operating modes and the role of the control word are covered; the control words themselves need only be mentioned.

## Programmable Peripheral Interface 8255

The 8255 provides 24 I/O lines in three 8-bit ports, configured by software.

- **Architecture:** Ports A, B and C; group A control (port A and upper C), group B control (port B and lower C); data bus buffer; read/write control logic.
- **Modes:**
  - Mode 0: simple input/output.
  - Mode 1: strobed input/output with handshake.
  - Mode 2: bidirectional bus (port A only).
- Port C lines can be used as handshake signals or bit-set/reset individually.
- The control register at A0 = 1, CS = 0 selects mode or bit set/reset.

Tiny example: control word 10000000B → all ports output in mode 0 (D7 = 1 sets mode 0, A/B/C configured output).

**Exam tip:** draw the block diagram and the pin diagram; explain mode 1 handshake signals (STB, IBF, INTR, ACK, OBF).

## Modes of Operation of 8255

- **Mode 0:** each port is a simple latch for output or buffer for input; no handshake.
- **Mode 1:** port A/B transfer with strobe and acknowledge; port C supplies handshake lines.
- **Mode 2:** port A is bidirectional; port C provides five handshake lines; port B can still operate in mode 0 or 1.

## Programmable Interval Timer 8254

The 8254 contains three independent 16-bit down counters used for delays, event counting and waveform generation.

- **Architecture:** data bus buffer, read/write logic, control word register, counters 0, 1 and 2 with CLK, GATE and OUT pins.
- **Modes:** 0 (interrupt on terminal count), 1 (hardware-retriggerable one-shot), 2 (rate generator), 3 (square wave), 4 (software-triggered strobe), 5 (hardware-triggered strobe).
- The counter is loaded with an initial value N; the output period depends on CLK frequency and N.
- The control word selects counter, read/write operation, mode and BCD/binary counting.

Tiny example: CLK = 1 MHz, N = 1000, mode 2 → OUT pulses every 1 ms.

**Exam tip:** know which mode is used for a square wave (mode 3) and which for a rate generator (mode 2).

## DMA Controller 8257

The 8257 moves data directly between memory and I/O without CPU involvement, using HOLD/HLDA.

- **Architecture:** four DMA channels (CH0–CH3), each with a 16-bit address register and a 16-bit count register; a 16-bit address bus, 8-bit data bus, control logic and priority resolver.
- **Functions:** address generation (increments/decrements), terminal count output, auto-reload, cycle stealing, rotating or fixed priority.
- The control word and mode register set channel enables, read/write direction, auto-load and cycle-stealing parameters.

Sequence: peripheral requests DRQ → 8257 asserts HRQ → CPU releases the bus (HLDA) → 8257 transfers → terminal count → bus returned.

**Exam tip:** explain the HOLD/HLDA handshake and why DMA is faster than programmed I/O.

## Interfacing Peripherals with 8086

- Decode the chip-select with address lines and the I/O/M control signal.
- Connect the data bus to D0–D7 (8255, 8254, 8257 are 8-bit devices).
- Use A0/A1 (or A0/A1/A2) for register selection within the chip.
- Check timing: the 8086 may require wait states for slow peripherals; READY inserts them.

## Quick self-check

1. How many I/O lines does the 8255 provide? 24 (ports A, B and C).
2. Which 8254 mode generates a square wave? Mode 3.
3. Why is DMA faster than interrupt-driven I/O? Data is transferred by hardware without executing instructions per byte.
