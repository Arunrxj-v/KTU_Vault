# Microprocessor And Microcontrollers (MR303) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the programmable peripheral devices that surround the 8086: the 8255 parallel interface, the 8259 interrupt controller, the 8251 serial interface and the 8237/8257 DMA controllers. Knowing their internal registers and operating modes is essential for building and programming 8086-based systems.

## The 8255 Programmable Peripheral Interface
The 8255 provides three 8-bit ports - A, B and C (C splits into upper and lower halves). Its modes are:
- **Mode 0:** simple input/output.
- **Mode 1:** strobed input/output with handshake signals.
- **Mode 2:** bidirectional bus, available on port A only.

The mode-set control word has D7 = 1, with D6-D5 selecting group A mode (port A plus upper C), D4/D3 setting port A/upper C direction, D2 selecting group B mode and D1/D0 setting port B/lower C direction. When D7 = 0, the bit-set/reset (BSR) mode sets or resets an individual port C bit using D3-D1 to select the bit and D0 to set or reset.

**Past KTU question:** Illustrate about modes of operation in 8255.
**Past KTU question:** Explain briefly about the control word of 8255.

## The 8259 Programmable Interrupt Controller
The 8259 handles up to eight interrupt sources and can be cascaded (to 64). Its architecture includes the Interrupt Request Register (IRR), In-Service Register (ISR), Interrupt Mask Register (IMR), priority resolver, interrupt-vector logic, cascade buffer/comparator, control logic, data bus buffer and read/write logic. Initialization words ICW1-ICW4 configure vector base, single or cascade connection, edge/level triggering and 8086 mode; operation command words OCW1-OCW3 mask sources, set priority-rotation schemes, read IRR/ISR and issue EOI. Priority modes include fully nested, automatic rotation, specific rotation and the special mask mode.

**Past KTU question:** Sketch and explain the architecture of 8259.

## The 8251 USART
The 8251 is a programmable serial interface supporting asynchronous (start/stop bits; baud factor 1, 16 or 64) and synchronous character-oriented modes. It contains a data bus buffer, read/write control logic, modem control, a transmitter (buffer plus shift register) and a receiver. A mode word selects synchronous/asynchronous operation, baud factor, character length, parity and stop bits; a command word enables transmitter/receiver (TXEN/RXEN), asserts DTR/RTS, resets errors and sends break. The status word reports TxRDY, RxRDY and parity, framing and overrun errors.

**Past KTU question:** Explain in detail about 8251.

## DMA: the 8237 and 8257
DMA moves data directly between memory and I/O without CPU involvement. The controller requests the bus (HRQ/HOLD), and the CPU acknowledges (HLDA) after finishing its current bus cycle. The **8237** has four channels, 8-bit data with a 16-bit address (plus page register), single/block/demand modes, auto-initialization, memory-to-memory transfer and rotating priority. The **8257** is a simpler four-channel controller with 8-bit data, 16-bit address, a mode-set register and per-channel read/write/verify selection with terminal-count output. Both use base/current address and count registers, command/status/mode registers, a mask register and a first/last flip-flop that manages register pairs.

**Past KTU question:** Illustrate about 8237 DMA controller.
**Past KTU question:** Draw and explain the functional block diagram of 8257 (DMA controller)
**Past KTU question:** Write a short note on the concept of DMA.

## Quick self-check
1. **Which 8255 mode is bidirectional and only on port A?** Mode 2.
2. **What does EOI in the 8259 do?** Clears the in-service bit so lower-priority interrupts can be serviced.
3. **Why does DMA need HOLD/HLDA?** To request and be granted ownership of the bus from the CPU.
