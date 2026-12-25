# Embedded Systems (MR405) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module studies the PIC microcontroller: its architecture, instruction set and addressing modes, then the peripherals that make it useful - timers, interrupt logic, CCP (capture/compare/PWM) modules and the analog-to-digital converter.

## Basic concept of PIC microcontroller and architecture
**Definition:** PIC (Peripheral Interface Controller) is a family of 8-bit RISC microcontrollers from Microchip, widely used in embedded control.
- **Harvard architecture** with separate program (flash) and data memories, plus instruction pipelining: while one instruction executes, the next is fetched.
- **RISC instruction set** - about 35 instructions for the mid-range PIC16 family.
- **W register** accumulator; register-file (banked data memory) architecture; special function registers (SFRs) for peripherals.
- Core support: watchdog timer, power-on and brown-out reset, sleep mode, oscillator options.
- Key registers: STATUS (carry, zero, digit-carry and bank-select bits), INDF/FSR for indirect addressing, PCL.

## Instruction set
- **Byte-oriented:** MOVF, ADDWF, ANDWF, INCF, DECF, CLRF ...
- **Bit-oriented:** BSF, BCF, BTFSS, BTFSC.
- **Literal and control:** MOVLW, ADDLW, GOTO, CALL, RETURN, RETLW, DECFSZ.
- Most execute in one instruction cycle; branches (GOTO, CALL, skip instructions) take two.

## Addressing modes
- **Immediate (literal):** the operand value is part of the instruction (MOVLW 0x55).
- **Direct:** the file-register address is in the instruction, with bank-select bits (RP0/RP1 in STATUS) choosing the bank.
- **Indirect:** the address is held in FSR and accessed through INDF.

**Exam tip:** Compare direct and indirect addressing with one code fragment each.

## Timers
- **TMR0:** 8-bit timer/counter with prescaler, overflow flag and interrupt; counts internal instructions or external pulses.
- **TMR1:** 16-bit timer with optional crystal oscillator input (useful for real-time clocks).
- **TMR2:** 8-bit timer with pre- and post-scaler, used as the timebase for CCP PWM.
- Delay example: with Fosc = 4 MHz (Tcy = 1 µs), a prescaler of 1:256 and count from 0 to 255 gives about 65.5 ms per overflow.

## Interrupt logic
- Interrupt sources: external INT pin, PORTB pin-change, TMR0/TMR1/TMR2 overflow, CCP1/CCP2, ADC, serial (USART, SSP).
- Control registers: **INTCON** (GIE, PEIE, T0IE, INT0IE + flags), **PIE1/PIR1** for peripheral enables and flags.
- GIE enables all interrupts; PEIE enables peripheral interrupts; the ISR is entered at the vector address 0x0004, with return via RETFIE.
- Latency equals a few instruction cycles; context saving must be handled in software.

## CCP modules
- **Capture:** on an event edge, the timer value is copied into CCPRxL/CCPRxH - used to measure pulse width, period or frequency.
- **Compare:** when TMR1 equals CCPRx, the module triggers an action (pin change, interrupt, timer reset).
- **PWM:** produces a square wave with programmable frequency and duty cycle, used for motor speed, LED dimming and power control.
  - PWM period: PR2 sets it as 1/((PR2+1) × 4 × Tosc × prescaler).
  - Duty cycle set by the 10-bit value CCPR1L:CCP1CON<5:4>.

**Exam tip:** Draw the CCP block diagram and list the three modes with one application each.

## ADC
- 10-bit successive-approximation ADC with multiplexed analog inputs.
- Control via ADCON0 (channel select, GO/DONE, ADC enable) and ADCON1 (port configuration, voltage reference).
- Requires an acquisition time before conversion; the result is a digital number 0-1023.
- Input voltage: Vin ≈ (result/1023) × Vref.

## Quick self-check
1. Why is PIC called RISC? - It has a small fixed instruction set (~35 instructions) with mostly single-cycle execution.
2. What are the three CCP modes? - Capture, compare and PWM.
3. How is the ADC input voltage found from the result? - Vin ≈ (result/1023) × Vref.
