# Microprocessor And Microcontrollers (MR303) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module moves to the 8051 microcontroller: its architecture and pin functions, register banks and stack, addressing modes, the main instruction groups and the on-chip timers. It forms the basis for the programming and interfacing modules that follow.

## Architecture of the 8051
The 8051 is an 8-bit microcontroller containing an 8-bit CPU, 4 KB on-chip ROM, 128 bytes of RAM, two 16-bit timers/counters, a full-duplex serial port, four 8-bit I/O ports, an ALU, accumulator and B register, PSW, stack pointer, 16-bit program counter and data pointer (DPTR), plus an oscillator. It uses a Harvard-style arrangement: program memory is separate from data memory, so code and data spaces have their own read signals (PSEN versus RD).

**Past KTU question:** Illustrate in detail about the architecture of 8051.

## Pin diagram of the 8051
The 40-pin device has:
- **Port 0 (P0.0-P0.7):** multiplexed address/data bus in external memory systems.
- **Port 1:** general-purpose I/O.
- **Port 2:** general-purpose I/O or upper address byte.
- **Port 3:** I/O with alternate functions (RXD, TXD, INT0, INT1, T0, T1, WR, RD).
- **Control:** ALE/PROG, PSEN, EA (tie low for external code), RST, XTAL1/XTAL2, Vcc and GND.

**Past KTU question:** Give a brief description about the pin diagram of 8051 microcontroller.

## Register banks and stack
Internal RAM 00H-1FH holds four register banks of eight registers (R0-R7); the PSW bits RS1:RS0 select the active bank. The stack lives in internal RAM and is pointed to by the 8-bit SP, which resets to 07H, so the first pushed byte goes to 08H. The stack grows upward and is used automatically by LCALL/ACALL and interrupts, and by PUSH/POP. Because it is only 8-bit and shares the 128-byte RAM, programs must place the stack where it will not collide with variables or banks.

**Past KTU question:** Discuss about register banks and stack.

## Addressing modes
- **Immediate:** MOV A, #55H.
- **Register:** MOV A, R3.
- **Direct:** MOV A, 30H.
- **Indirect:** MOV A, @R0 (also @R1, @DPTR).
- **Relative:** SJMP label (offset from PC), used by conditional jumps.
- **Absolute:** AJMP/ACALL within a 2 KB page.
- **Indexed:** MOVC A, @A+DPTR or @A+PC for table lookup.

**Past KTU question:** With example explain about the addressing modes of 8051.
**Past KTU question:** Give a detailed description about 8051 addressing modes with example.

## Instruction set
- **Arithmetic:** ADD, ADDC, SUBB, INC, DEC, MUL AB (product in A:B), DIV AB (quotient A, remainder B), DA A (decimal adjust after BCD addition).
- **Logical:** ANL, ORL, XRL, CPL, RL, RR, RLC, RRC, SWAP.
- **Jump and call:** SJMP, AJMP, LJMP; JZ, JNZ, JC, JNC, JB, JNB, JBC; CJNE and DJNZ; ACALL, LCALL, RET, RETI. A jump does not return; a call pushes the return address and resumes with RET/RETI.

**Past KTU question:** Discuss in detail about arithmetic instructions of 8051.
**Past KTU question:** Write down the various logic instructions used in 8051 and give an example for each instruction.
**Past KTU question:** With example explain about Jump instructions in 8051.
**Past KTU question:** Differentiate between Jump and Call instructions.

## Timers of the 8051
The 8051 has timer 0 and timer 1, each 16-bit (TH0/TL0, TH1/TL1). TMOD selects mode and timer/counter operation; TCON holds run bits (TR0, TR1) and overflow flags (TF0, TF1). Mode 0 is 13-bit, mode 1 is 16-bit, mode 2 is 8-bit auto-reload and mode 3 splits timer 0. Timers count machine cycles for delays or external pulses for counting, and overflow can generate an interrupt.

**Past KTU question:** Discuss briefly about the timer sections of 8051.

## Quick self-check
1. **Where is the stack in the 8051?** Internal RAM, addressed by SP.
2. **Which PSW bits select the register bank?** RS1 and RS0.
3. **What does MUL AB leave in A and B?** Low byte in A, high byte in B.
