# MICROCONTROLLERS AND EMBEDDED SYSTEMS (RAT206) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers 8051 programming and peripherals: timers and counters, serial communication, interrupts and priority, and interfacing with common devices such as LEDs, LCDs, ADCs, DACs, the LM35 sensor and seven-segment displays using embedded C.

## Timers/counters: TMOD and TCON
The 8051 has two 16-bit timers/counters (T0, T1). TMOD sets the mode:

- M0 = 0, M1 = 0: mode 0, 13-bit timer.
- M0 = 1, M1 = 0: mode 1, 16-bit timer.
- M0 = 0, M1 = 1: mode 2, 8-bit auto-reload.
- M0 = 1, M1 = 1: mode 3, split timer (T0 only).

TMOD also has gate and counter/timer select bits (C/T = 0 timer, 1 counter). TCON holds TR0/TR1 (run control) and TF0/TF1 (overflow flags).

Timer delay: t = (65536 - initial count) × machine cycle, with machine cycle = 12/fosc (1 µs at 12 MHz).

**Exam tip:** For a 50 ms delay at 12 MHz, counts = 50,000 and the initial value is 65536 - 50000 = 15536 = 3CB0H.

## Serial communication: SBUF, SCON, PCON
The serial port is a full-duplex UART. SBUF is the transmit/receive buffer (write to send, read to receive). SCON sets the mode (SM0, SM1), the multiprocessor bit (SM2), receive enable (REN) and the transmit/receive interrupt flags (TI, RI). Modes: 0 shift register, 1 8-bit UART with variable baud (timer 1), 2 9-bit fixed baud, 3 9-bit variable baud. The SMOD bit in PCON doubles the baud rate. In mode 1: baud = (2^SMOD/32) × fosc/(12 × (256 - TH1)).

## Interrupts and priority
There are five interrupt sources: TF0, TF1, RI/TI (serial), INT0 and INT1. The IE register enables them (EA global enable plus EX0, ET0, EX1, ET1, ES). IP sets one of two priority levels; a higher-priority interrupt can interrupt a lower-priority service routine. Interrupt vectors are at fixed addresses (external 0 at 0003H, timer 0 at 000BH, serial at 0023H).

## Interfacing peripherals
- **LED:** through a resistor to a port pin; 8051 ports sink current better than they source it.
- **LCD (16×2):** data bus D0-D7 plus RS, RW and E control lines; send commands (clear, cursor) and characters.
- **ADC (e.g., 0808/0809):** converts an analogue input to 8 bits, interfaced with START, EOC and OE signals.
- **DAC (e.g., 0808):** 8-bit input produces an analogue output, Vout = Vref × D/256.
- **LM35:** analogue temperature sensor with 10 mV/°C output; it needs an ADC.
- **Seven-segment LED:** common anode or cathode; each segment is driven through a current-limiting resistor (or driver), and digits are multiplexed rapidly.

In embedded C these are programmed by writing to SFRs with `sfr` and `sbit` declarations.

## Quick self-check
1. Which TMOD mode gives a 16-bit timer? - Mode 1.
2. Give the timer delay formula. - Delay = (65536 - initial count) × machine cycle.
3. Which register holds serial transmit/receive data? - SBUF.
