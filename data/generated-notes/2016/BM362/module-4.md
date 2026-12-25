# Mechatronics (BM362) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
The controller is the brain of a mechatronic system. This module compares microprocessors and microcontrollers, outlines the 8051, describes interfacing and communication, and introduces the PLC and ladder logic used in industrial automation.

## Microprocessor versus microcontroller
- A **microprocessor** (e.g., 8085) is a CPU only; it needs external memory and I/O. It is general-purpose.
- A **microcontroller** (e.g., 8051, ARM Cortex-M) integrates CPU, RAM, ROM/Flash, timers and I/O ports on one chip. It suits embedded control: compact, low power, deterministic.
- Key ideas: interrupts, timers, watchdog, clock speed versus determinism.

## 8051 architecture (outline)
8-bit CPU, 4 KB on-chip ROM, 128 bytes RAM, four I/O ports, two 16-bit timers/counters, a full-duplex serial port and five interrupt sources. Harvard architecture (separate program and data memory). Registers include the accumulator, PSW and stack pointer. A simple assembly sequence:

`MOV A, #05H` / `ADD A, #03H`

leaves 08H in the accumulator.

## Interfacing
- **Digital input**: switches need pull-ups and debouncing.
- **Analogue input**: an ADC (e.g., ADC0808) converts sensor voltages; sampling rate and resolution matter.
- **Output**: LEDs with series resistors, relays with a driver transistor and diode, motors through an H-bridge.
- **Displays**: seven-segment and LCD modules.
- Timers generate delays and PWM; interrupts handle asynchronous events.

## Embedded software
Programs range from a super-loop with interrupts to a real-time operating system (RTOS). Determinism - meeting deadlines - matters more than raw speed in control. A watchdog timer resets the controller if the program hangs.

## Programmable logic controller (PLC)
A PLC is an industrial digital computer for automation, designed for the factory floor.
- **Architecture**: CPU, memory, input and output modules, power supply and programming device; rugged, isolated and modular.
- **Scan cycle**: read inputs -> execute the ladder program -> update outputs; repeat. Scan time affects response.
- **Ladder logic**: contacts, coils, timers (TON, TOF), counters and latches. A classic start-stop circuit uses a normally open start push button in parallel with a sealing contact of the output coil.
- PLCs differ from microcontrollers by their ruggedness, isolation, standard programming and cost; microcontrollers win on size and unit cost.

## Communication
Serial links (RS-232, RS-485), chip-level buses (I2C, SPI), the CAN bus in vehicles, Ethernet in factories, and wireless links (Wi-Fi, Bluetooth, Zigbee, LoRa) for IoT systems. HMIs and SCADA systems supervise PLC networks.

## Quick self-check
1. **Give two differences between a microprocessor and a microcontroller.** External memory/I-O needed vs integrated on-chip; general computing vs embedded control.
2. **Describe the PLC scan cycle.** Read inputs, execute the program, update outputs, then repeat.
3. **What is the role of a watchdog timer?** It resets the system if the program stops responding, improving reliability.
