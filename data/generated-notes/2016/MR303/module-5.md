# Microprocessor And Microcontrollers (MR303) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers hardware interfacing around the 8051: external program and data memory, parallel and serial ADCs, a DAC and a DC motor. Each case follows the same pattern - understand the device's control pins, map it into the 8051 address space or a port, then write a short polling program.

## External memory interfacing
For external memory, EA must be tied low. Port 0 supplies the multiplexed low address/data byte, latched by ALE into an 8282-style latch to form A0-A7; port 2 provides A8-A15. PSEN is the read strobe for program memory, while RD/WR strobe data memory. A typical map might place a 4 KB EPROM at 0000H-0FFFH and a 2 KB RAM at 8000H-87FFH; the RAM's chip-select is decoded when A15 = 1, and the ROM is selected when A15 = 0. The addresses are then accessed by MOVC (code) and MOVX (data) instructions.

**Past KTU question:** Illustrate in detail about external memory interfacing with 8051.
**Past KTU question:** Design an 8051 based system interfaced with external ROM and RAM. Also show the address mapping.

## Parallel ADC interfacing
A typical parallel ADC (ADC0808/0809) has an 8-channel analog multiplexer, address pins A/B/C, ALE, START, EOC, OE, a clock input and a reference voltage. Connect the data outputs to port 1 (or port 0 through a latch), drive ALE and START from P3 pins, poll EOC, then assert OE and read the byte:

```asm
    MOV P1,#0FFH        ; port 1 as input
    SETB P3.0           ; ALE/START pulse
    CLR P3.0
WAIT: JNB P3.1,WAIT     ; wait for EOC
    SETB P3.2           ; OE
    MOV A,P1            ; read converted value
    CLR P3.2
```

**Past KTU question:** Write a short note on parallel ADC interfacing.
**Past KTU question:** Design the interfacing of parallel ADC with 8051.

## Serial ADC interfacing
A serial ADC such as the ADC0831 uses CS, CLK and DO. The 8051 bit-bangs the clock and shifts the bits into the accumulator:

```asm
    CLR P3.0            ; CS low
    CLR P3.1            ; clock low
    ...                 ; for each of 8 bits:
    SETB P3.1           ; clock high
    MOV C,P3.2          ; sample DO
    RLC A               ; shift in
    CLR P3.1            ; clock low
    SETB P3.0           ; CS high
```

**Past KTU question:** Discuss briefly about Serial ADC interfacing.
**Past KTU question:** How can we interface serial ADC with 8051 microcontroller?

## DAC interfacing
The DAC0808 has eight digital inputs and two complementary current outputs; an op-amp (for example a 741 or LM351) converts the current to a voltage. Port 1 drives the digital input, so the output voltage is Vout = -Vref x (D/256). Writing a ramp to P1 produces a staircase that can drive the DC motor control or the sine table in Module 4.

**Past KTU question:** Discuss briefly about DAC interfacing.
**Past KTU question:** Explain how we can interface of digital to analog converter with 8051.

## DC motor interfacing
The 8051 cannot source motor current, so use a driver such as ULN2003 (Darlington) or L293D (H-bridge, allows direction reversal). The motor is connected to the driver output and a flyback diode protects against inductive spikes:

```asm
    MOV P1,#0AH         ; drive one L293 input pair
    ACALL DELAY_1MS
    MOV P1,#00H         ; stop
```
Speed can be varied by pulse-width modulation - toggling the pin with different on/off delays while keeping the period fixed.

**Past KTU question:** Write a program to interface DC motor with 8051.

## Quick self-check
1. **Which pin must be low for external program memory?** EA.
2. **Which instruction reads external data memory?** MOVX.
3. **Why is a driver needed for a DC motor?** The 8051 pins cannot supply motor current, and the inductive load needs protection.
