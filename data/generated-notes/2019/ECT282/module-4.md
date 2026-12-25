# Microcontrollers (ECT282) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the 8051 timers/counters, serial communication (modes, protocols, RS-232 and serial port programming), and interrupt programming with priority settings.

## Timer/counter fundamentals
The 8051 has two 16-bit timer/counters, Timer 0 and Timer 1, built from TH0/TL0 and TH1/TL1.

- Timer mode: counts internal machine cycles (clock = oscillator/12).
- Counter mode: counts falling edges on T0 (P3.4) or T1 (P3.5).
- TMOD sets mode (bits 0–3 for Timer 0, 4–7 for Timer 1): M1:M0 choose mode 0 (13-bit), 1 (16-bit), 2 (8-bit auto-reload), 3 (split timer 0). C/T selects timer or counter, GATE enables software/hardware control.
- TCON holds TR0, TR1 (run) and TF0, TF1 (overflow flags).

Mode 1 delay example: 16-bit count, overflow after 2^16 counts. For a 50 ms delay at 1 μs per count: count = 50000 = C350H, so load TH0 = C3H, TL0 = 50H, set TR0 and poll TF0.

**Exam tip:** Reload value = 65536 − required counts in Mode 1. In Mode 2, TH reloads TL automatically, giving precise baud rates.

## Serial communication
Serial data transfer sends bits one at a time; it is classified as synchronous or asynchronous, simplex, half-duplex, or full-duplex.

- SBUF is the serial data buffer; writing transmits, reading receives.
- SCON controls mode (SM0, SM1), multiprocessor bit (SM2), receive enable (REN), and flags TI (transmit) and RI (receive).
- Modes: 0 shift register (fclk/12), 1 8-bit UART variable baud, 2 9-bit fixed baud, 3 9-bit variable baud.
- Baud rate in modes 1 and 3 is set by Timer 1 overflow; oscillator 11.0592 MHz is common because it yields exact standard baud rates.

RS-232 is a standard point-to-point interface with ±12 V signal levels and pins TXD, RXD, RTS, CTS, GND. The 8051's TTL levels (0–5 V) need a MAX232 line driver to match RS-232 levels. It connects DTE–DCE through a DB-9 connector.

Transmitting:
```
MOV SBUF,A
JNB TI,$      ; wait
CLR TI
```
Receiving uses JNB RI,$ then MOV A,SBUF and CLR RI.

**Exam tip:** TI and RI must be cleared in software after each transfer.

## Interrupt programming
Interrupt sources: INT0, TF0, INT1, TF1, RI/TI. Each has a vector: 0003H, 000BH, 0013H, 001BH, 0023H.

- IE (A8H) enables: EX0, ET0, EX1, ET1, ES, EA (global).
- IP (B8H) sets priority: two levels only. Higher-priority interrupt preempts a lower one; same priority is resolved by a fixed polling order (INT0, TF0, INT1, TF1, serial).
- PX0, PT0, PX1, PT1, PS each select high priority.

Example: enable Timer 0 interrupt: SETB ET0; SETB EA.

**Exam tip:** Set IE and IP by bit addressing for clarity, and keep ISRs short with RETI at the end.

## Quick self-check
1. How is Timer 0 configured as a 16-bit timer? TMOD bits M1:M0 = 01, C/T = 0, then set TR0.
2. Which SFR holds serial enable and flags? SCON (REN, TI, RI).
3. What is the vector address for external interrupt 0? 0003H.
