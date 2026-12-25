# Industrial Automation (MRT294) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

The programmable logic controller (PLC) is the central workhorse of factory automation. This module explains PLC architecture, its cyclic scan operation, ladder programming with timers and counters, PID control in a PLC, and how PLCs compare with DCS and PC-based control.

## PLC architecture and operation

A PLC contains:

- **CPU** with memory (program, data, diagnostics).
- **Power supply.**
- **Input modules** - discrete and analog, with optoisolation.
- **Output modules** - relay, transistor or triac.
- **Communication interface** and programming port.

Operation is cyclic, called the **scan cycle**:

1. Read inputs into the input image table.
2. Execute the user program rung by rung.
3. Update the output image table to the output modules.
4. Housekeeping (watchdog, communication, diagnostics).
5. Repeat.

**Scan time** is typically 1-50 ms. A slow scan can miss short input pulses, which is why critical events use interrupts or high-speed counters.

**Exam tip:** Draw the scan cycle and the architecture block diagram; questions often ask for both.

## Ladder logic basics

Ladder diagrams show a power rail on each side, with contacts (examine if closed/open), coils and function blocks as rungs. Common element forms:

- `| |` normally open contact, `|/|` normally closed contact.
- `( )` output coil, `(/)` negated coil.
- Set/reset latches, timers and counters.

Combinational logic maps directly: AND is series contacts, OR is parallel contacts, NOT is a normally closed contact. A ladder for `Y = (X1 + X2)·X3` puts X1 and X2 in parallel, in series with X3, driving coil Y.

## Timers and counters

- **TON (on-delay)** - output turns on after the input has been true for the preset time.
- **TOF (off-delay)** - output turns off after the input goes false for the preset time.
- **RTO (retentive on-delay)** - accumulates time and keeps it when the input drops.

Counters have count-up (`CTU`), count-down (`CTD`) and up/down variants with preset and accumulated values. A motor that runs for 10 s every 5 s is a classic timer-driven oscillator; combining a timer with a counter gives batch counting.

## Data handling, arithmetic and program control

- **Move instructions** - MOV (single word), MOVE block (multiple words); they transfer values between memory locations.
- **Data handling** - shift registers, table operations, conversions (BCD to integer, integer to real).
- **Arithmetic** - ADD, SUB, MUL, DIV, compare (EQ, NE, GT, LT, GE, LE).
- **Program control** - jump (JMP), label (LBL), subroutine call, master control relay (MCR).

**MCR note:** An MCR zone forces its outputs off. Retentive instructions inside an MCR zone can hold stale state when the zone is disabled, which is why they should not be placed there.

## PID control in PLCs

A PLC can run a PID loop with the discrete form:

`u[k] = Kp e[k] + Ki Ts Σe + (Kd/Ts)(e[k]-e[k-1])`

Practical features include auto/manual transfer, anti-windup, setpoint ramping and bumpless transfer. PID is used for pressure, flow, temperature and level loops.

## PLC versus DCS versus PC-based control

- **PLC** - fast discrete logic, rugged, distributed, good for machines and interlock logic.
- **DCS** - process-oriented, many analog loops, integrated operator stations, used in large continuous plants.
- **PC-based control** - high computing power and data handling, but needs industrial hardening and reliable OS.

Many modern plants combine all three over industrial networks.

## Quick self-check

1. Describe the PLC scan cycle.
Answer: Read inputs, solve the program, update outputs, do housekeeping, then repeat.
2. Differentiate on-delay and off-delay timers.
Answer: TON delays turning on after the input goes true; TOF delays turning off after the input goes false.
3. Why avoid retentive instructions inside an MCR zone?
Answer: When the zone is disabled the retentive bits can retain stale values and cause unexpected operation on re-enable.

