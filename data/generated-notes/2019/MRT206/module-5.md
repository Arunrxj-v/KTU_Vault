# Microprocessor And Embedded Systems (MRT206) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module moves from the microcontroller to the embedded system as a whole: its characteristics, the software toolchain, embedded C, hardware interfacing, the product life cycle, and a complete case study of an 8051-based automotive dashboard.

## Embedded systems
**Past KTU question:** List the characteristics of embedded system. Define compiler.

**Past KTU question:** Explain in detail the hard and soft embedded systems.

- **Characteristics:** application-specific; usually resource-constrained (memory, power); real-time with deadlines; reactive (sensors/actuators); reliable and often safety-critical; frequently no operating system or a small RTOS; long life in the field; cost-sensitive.
- **Hard real-time:** a missed deadline is a system failure - airbag deployment, pacemaker, flight control.
- **Soft real-time:** late results are degraded but tolerable - video streaming, a printer queue.
- **Compiler:** a program that translates source code in a high-level language into target machine code, performing lexical analysis, parsing, semantic analysis, optimisation and code generation (then assembling and linking).

**Past KTU question:** What are the operations performed by a compiler in an embedded processor?

Preprocessing, lexical analysis, syntax analysis (parsing), semantic analysis, intermediate code generation, optimisation (for code size and speed, important on small targets), target code generation, followed by assembly and linking to produce a hex file for the microcontroller.

**Past KTU question:** List out some `Include' header files used in `C' language in embedded system?

`<reg51.h>` / `<8051.h>` (SFR definitions), `<stdio.h>`, `<string.h>`, `<math.h>`, `<stdint.h>`, and vendor headers such as `<avr/io.h>` for AVR or `<stm32f4xx.h>` for STM32.

**Past KTU question:** Explain briefly the basic structure of embedded c programming.

```c
#include <reg51.h>        // 1. include headers
sbit LED = P1^0;          // 2. declarations / SFR bits
void delay(unsigned int); // 3. function prototypes
void main(void) {         // 4. main
    while (1) {           // 5. infinite super-loop
        LED = ~LED; delay(500);
    }
}
void delay(unsigned int t) { /* 6. delay routine / ISRs elsewhere */ }
```
Key parts: includes, global declarations, main with an infinite loop, interrupt service routines, and hardware access through SFR/memory-mapped registers.

**Past KTU question:** Write an embedded C program to blink LEDs connected to PORT1 of the microcontroller.

```c
#include <reg51.h>
void delay(unsigned int t) { unsigned int i, j; for (i=0;i<t;i++) for (j=0;j<1275;j++); }
void main(void) {
    while (1) { P1 = 0x00; delay(500); P1 = 0xFF; delay(500); }
}
```

## Interfacing a stepper motor
**Past KTU question:** With the help of a neat diagram and pseudocode, explain how a stepper motor is interfaced to a microcontroller.

- The 8051 cannot drive the motor coils directly; use a driver such as ULN2003 (Darlington array) with flyback diodes, from port pins to the four coils (A, B, C, D) of a unipolar motor.
- Step sequence (full step, one-phase): 1000 → 0100 → 0010 → 0001 → repeat; half-step uses eight states for finer resolution.
- Pseudocode: `while(1){ for each pattern in table { P1 = pattern; delay(step_delay); } }` - the delay sets speed, reversing the table order reverses direction.

## Embedded product life cycle
**Past KTU question:** Explain the waterfall model of embedded product life cycle management.

The waterfall model proceeds in sequence: **requirements** → **architecture/design** → **implementation** → **unit and integration testing** → **system validation** → **deployment** → **maintenance**. Each phase ends with a review before the next begins. It suits well-understood requirements but is inflexible (changes are costly) - iterative and spiral models are preferred for uncertain requirements. Embedded projects add hardware/software co-design, prototype bring-up and field validation to the cycle.

## Case study: 8051 car dashboard
**Past KTU question:** 8051 (12 MHz, 12-clock machine cycle) monitors a drunken driver and a front collision using a breath analyser and impact sensor.

- **Block schematic:** 8051 with crystal and reset; ignition switch → P0.3; breath analyser → P0.1; impact sensor → P0.2; speedometer → P1 (8-bit speed); LEDs → P2.4 (warning), P2.2 (hazard), P2.0 (accelerometer disconnect); safety balloon → P2.3; LCD on a port for messages.
- **Parallel checking strategy:** the 8051 is single-core, so "parallel" checking is time-sliced with Timer 0 interrupts. A 1-second timer interrupt updates a seconds counter: every tick, read P0.2 (impact); every 60th tick, read P0.1 (breath). Flags set by the ISR are serviced by the main loop.
- **Delay routine for 1 second:** at 12 MHz, one machine cycle = 1 µs. Nested loops:

```
DELAY:  MOV R1, #10      ; outer
L2:     MOV R2, #200     ; middle
L1:     MOV R3, #250     ; inner
        DJNZ R3, $      ; 2 us each -> 500 us
        DJNZ R2, L1     ; 200 x 500 us = 100 ms
        DJNZ R1, L2     ; 10 x 100 ms = 1 s
        RET
```
- **Logic:** if ignition high (P0.3), start. If breath analyser high (P0.1): warning LED and hazard lights on (P2.2 high), display "Drunken Driving" at LCD address 30H. If speed ≥ 40 km/h also disconnect the accelerometer (P2.0 high); reconnect at ≤ 20 km/h. If impact high while running: safety balloon on (P2.3 high), LED P2.4 on, display "Vehicle Collision" at 50H.
- **Flow chart:** start → initialise ports/timer → ignition? → read sensors → decision branches → actuate/display → loop. Draw it as a standard flowchart with decision diamonds.
- **Assembly sketch (main loop):**

```
MAIN:  JB P0.3, MAIN        ; wait for ignition
LOOP:  JB P0.1, DRUNK       ; breath high?
       JB P0.2, IMPACT      ; impact high?
       SJMP LOOP
DRUNK: SETB P2.2            ; hazard lights
       ; display "Drunken Driving"
       MOV A, P1            ; speed
       CJNE A, #40, CHK20   ; compare 40 km/h
CHK20: JNC SPEEDOK          ; if < 40 skip
       SETB P2.0            ; disconnect accelerometer
SPEEDOK: SJMP LOOP
IMPACT: SETB P2.3           ; safety balloon
        SETB P2.4
        ; display "Vehicle Collision"
        SJMP LOOP
```
- **Comments:** LEDs are common-cathode, so a high port bit lights them; the sensor inputs are polled with debounce; the LCD needs a write routine; and the accelerometer reconnects when speed ≤ 20 km/h.

**Exam tip:** For this kind of case study, marks are split across block diagram, timing/delay calculation, flowchart, pseudocode with comments and the checking strategy - cover each part explicitly.

## Quick self-check
1. **Define compiler.** - A program that translates high-level source code into machine code for a target processor.
2. **Hard vs soft real-time?** - Hard: a missed deadline is a failure; soft: late output degrades quality but is acceptable.
3. **How is 1 s generated at 12 MHz?** - A nested-loop delay using the 1 µs machine cycle (e.g. 10 × 200 × 250 × 2 µs).
