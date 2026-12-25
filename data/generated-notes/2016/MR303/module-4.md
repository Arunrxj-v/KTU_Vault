# Microprocessor And Microcontrollers (MR303) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module applies the 8051 instruction set to complete assembly programs: exact delay generation, square-wave output, multi-byte arithmetic, block comparison and sine-wave generation through a DAC. The examples use the standard assumption of a 12 MHz crystal, where one machine cycle is 1 microsecond.

## Delay subroutine for exactly 1 ms
At 12 MHz each machine cycle lasts 12/12 MHz = 1 us. Count cycles: MOV Rn,#data = 1, NOP = 1, DJNZ = 2, RET = 2.

```asm
DELAY_1MS:
    MOV R1,#249     ; 1 cycle
L1: NOP             ; 1 cycle
    NOP             ; 1 cycle
    DJNZ R1,L1      ; 2 cycles x 249 = 498
    NOP             ; 1 cycle
    RET             ; 2 cycles
```
Total = 1 + 249x4 + 1 + 2 = 1000 cycles = 1 ms.

To make a 50 Hz square wave on P2.0, remember that 50 Hz has a 20 ms period, so the pin must toggle every 10 ms:

```asm
AGAIN: CLR P2.0
       ACALL DELAY_10MS
       SETB P2.0
       ACALL DELAY_10MS
       SJMP AGAIN
DELAY_10MS:
       MOV R2,#10
L2:    ACALL DELAY_1MS
       DJNZ R2,L2
       RET
```

**Past KTU question:** The crystal frequency is 12 MHz. Make a subroutine for 8051 that will generate a delay of exact 1 ms. Use this delay to generate a square wave of 50 Hz on pin P2.0.

## 16-bit subtraction
Treat R6:R7 and R4:R5 as 16-bit registers and store the result (R6:R7) at 20H (low) and 21H (high):

```asm
    MOV A,R7
    CLR C
    SUBB A,R5
    MOV 20H,A
    MOV A,R6
    SUBB A,R4
    MOV 21H,A
```

**Past KTU question:** Write a 8051 program by treating 16-17 and r4-r5 as two 16 bit registers, perform subtraction between them and store the result in 20h (lower byte) and 21h (higher byte).

## 16-bit addition and 8-bit multiply/divide

```asm
; 16-bit addition: R6:R7 + R4:R5 -> 20H (low), 21H (high)
    MOV A,R7
    ADD A,R5
    MOV 20H,A
    MOV A,R6
    ADDC A,R4
    MOV 21H,A

; 8-bit multiply and divide
    MOV A,#25
    MOV B,#4
    MUL AB          ; A = low product, B = high product
    MOV A,#100
    MOV B,#7
    DIV AB          ; A = quotient (14), B = remainder (2)
```

**Past KTU question:** Write an assembly language program for 8051 to perform 8-bit multiplication and division.
**Past KTU question:** Write an assembly program to perform 16-bit addition.

## Counting equal bytes in two blocks
Compare 17 bytes at 30H-40H with 50H-60H and keep the count in R3:

```asm
    MOV R0,#30H
    MOV R1,#50H
    MOV R2,#11H      ; 17 bytes (11H)
    MOV R3,#0
LOOP:
    MOV A,@R0
    XRL A,@R1
    JNZ NEXT
    INC R3
NEXT:
    INC R0
    INC R1
    DJNZ R2,LOOP
    SJMP $
```

**Past KTU question:** Write a 8051 program to find out how many equal bytes between two memory blocks 30h to 40h and 50h to 60h.

## Sine wave using a DAC
A DAC connected to port 1 converts a table of samples into a stepped sine wave:

```asm
START:  MOV DPTR,#SIN_TAB
        MOV R1,#0
AGAIN:  MOV A,R1
        MOVC A,@A+DPTR
        MOV P1,A
        INC R1
        CJNE R1,#12,AGAIN
        SJMP START
SIN_TAB: DB 128,192,238,255,238,192,128,64,18,0,18,64
```

**Past KTU question:** Write the algorithm and program for 8051 to generate sine wave using DAC.

## Quick self-check
1. **Why is 1 machine cycle 1 us at 12 MHz?** One cycle uses 12 clock periods.
2. **How does SUBB differ from SUB?** SUBB also subtracts the carry flag.
3. **What does CJNE do?** Compares and jumps if not equal, setting carry on borrow.
