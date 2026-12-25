# MICROCONTROLLERS AND EMBEDDED SYSTEMS (RAT206) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces embedded systems - their definition, features, architecture, tool chain and design process - and then the basics of embedded operating systems, including kernel functions, process states and the difference between a real-time OS and a general-purpose OS.

## Definition and features of embedded systems
An embedded system is a dedicated computer with software embedded in hardware, designed for a specific function within a larger device. Features: single purpose, real-time constraints, limited memory and power, high reliability, often no user interface, and interaction with the environment through sensors and actuators. Robotics applications include motor controllers, robot arms, automated guided vehicles, drones and humanoid robots.

## Embedded system architecture: hardware, software, tool chain
**Hardware:** processor or controller (microcontroller, microprocessor, DSP, FPGA), SoC (CPU plus peripherals on one chip), memory (ROM/flash, RAM, EEPROM), peripherals (timers, ADC, UART, GPIO), power supply, sensors and actuators.

**Software:** application, middleware, OS, device drivers and bootloader.

**Tool chain:** assembler, interpreter, compiler, linker, loader and debugger, along with IDE, emulator, simulator and JTAG tools. Cross-compilation produces target code on a host machine.

## Embedded system design process
The design flow is: requirement analysis -> specification development -> hardware and software co-design -> module integration -> testing (unit, integration, system, acceptance). Requirements cover functionality, performance, power, cost, reliability and time-to-market. Co-design decides which functions go into hardware and which into software.

## Introduction to the embedded OS
The functional layers of a computer system are application, OS/middleware, drivers and hardware. Kernel functions (overview): task/process management, scheduling, memory management, interrupt handling, inter-process communication, device management and timers.

A task or process is a program in execution. Its five states are:

1. **New**
2. **Ready**
3. **Running**
4. **Waiting (blocked)**
5. **Terminated (exit)**

Transitions occur on scheduling, I/O wait, I/O completion and termination.

An **RTOS** is a real-time operating system that guarantees timing deadlines. Compared with a general-purpose OS, an RTOS focuses on determinism and worst-case response time, uses priority-based (usually preemptive) scheduling, has a small footprint and cares less about average throughput. A **GPOS** focuses on fairness, throughput and user experience with non-deterministic timing.

## Quick self-check
1. Define an embedded system. - A dedicated computer performing a specific function within a larger system.
2. List the five states of a process. - New, ready, running, waiting, terminated.
3. Give the key difference between an RTOS and a GPOS. - An RTOS guarantees bounded response time; a GPOS optimises fairness and throughput.
