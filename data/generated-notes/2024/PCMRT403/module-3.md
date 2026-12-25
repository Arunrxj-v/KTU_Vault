# Computer Architecture and Microcontroller (PCMRT403) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from assembly to C programming for the 8051: variables and delays, port programming, code conversion, and interfacing peripherals such as a stepper motor, DAC and ADC. It also covers timer/counter modes and serial data transfer through the SFRs.

## C programming for the 8051
Standard C is used with microcontroller extensions. Variables must be located in the small memory space:

```c
#include <reg51.h>
sbit LED = P1^0;          // bit-addressable pin
unsigned char count;     // in internal RAM

void delay(unsigned int t) {
  unsigned int i, j;
  for (i = 0; i < t; i++)
    for (j = 0; j < 120; j++);   // ~1 ms per unit at 12 MHz
}

void main() {
  while (1) { LED = ~LED; delay(500); }
}
```

- `sfr` declares a special function register, `sbit` a single bit.
- `code` keeps constants in ROM, `data` in internal RAM, `xdata` in external RAM.
- Delay loops are calibrated against the clock - the 8051 executes one machine cycle in 12 oscillator periods.

## Port programming and code conversion
Writing to a port latch (P1 = 0x55) drives the pins; reading a pin reads the pin state. To use a pin as input, first write 1 to it.

Common conversions:
- **Hex to BCD:** split a byte into two nibbles and map to decimal digits.
- **Binary to ASCII:** add 0x30 for digits, 0x37 for A-F.
- **BCD to binary:** N = 10*high digit + low digit.
- **Packed BCD** stores two decimal digits per byte.

## Interfacing: stepper motor, DAC and ADC
**Stepper motor (unipolar, four-phase):** energise the coils in sequence. Half-step sequence 1000, 1100, 0100, 0110, 0010, 0011, 0001, 1001 gives finer movement; a driver transistor array (ULN2003) supplies the coil current. Step angle = 360 / (steps per revolution).

**DAC (e.g. DAC0808):** an 8-bit digital word produces an analogue current; an op-amp converts it to voltage. Output Vout = Vref x D / 256. Used to generate waveforms (sine via lookup table).

**ADC (e.g. ADC0808):** successive approximation, 8 channels selected by address lines, start conversion, wait for EOC, read the 8-bit result. Digital value = Vin x 255 / Vref. A potentiometer or sensor provides the input.

## Timers/counters
TMOD selects mode and function (GATE, C/T, M1, M0):

- **Mode 0:** 13-bit timer.
- **Mode 1:** 16-bit timer (max 65536 counts) - delays and event counting.
- **Mode 2:** 8-bit auto-reload - baud rate generation.
- **Mode 3:** Timer 0 split into two 8-bit timers.

```c
TMOD = 0x01;        // timer 0, mode 1
TH0 = 0xFC; TL0 = 0x18;  // 1000 counts -> 1 ms at 1 MHz timer clock
TR0 = 1;
while (!TF0);
TF0 = 0;           // clear the overflow flag
```

As counters they count pulses on T0/T1 pins, useful for frequency measurement.

## Serial data transfer
The 8051 UART is full duplex through SBUF (transmit and receive buffers share the address but are separate). SCON controls it:
- **SM0, SM1** - mode select (mode 1: 8-bit UART, variable baud rate; mode 0: shift register; mode 2/3: 9-bit with fixed/variable baud).
- **REN** - enable receiver; **TI** - transmit interrupt flag; **RI** - receive interrupt flag.

```c
void tx(unsigned char c) {
  SBUF = c;
  while (!TI);
  TI = 0;
}
```

Baud rate in mode 1 comes from timer 1 overflow, commonly timer 1 in mode 2: baud = (2^SMOD/32) x (fosc / (12 x (256 - TH1))). At 11.0592 MHz, TH1 = 0xFD gives 9600 baud. Connect TXD to RXD of the other device and share ground (cross-over for two devices).

**Exam tip:** The baud-rate formula and SCON bits are frequently asked - remember TI/RI must be cleared in software.

## Quick self-check
1. Why is 11.0592 MHz so common with the 8051? - It divides exactly to standard baud rates.
2. DAC0808 output for Vref = 5 V and D = 128? - About 2.5 V.
3. Which timer mode is used for baud rate generation? - Mode 2 auto-reload.
