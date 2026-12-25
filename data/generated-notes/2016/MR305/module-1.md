# Plc And Data Acquisition Systems (MR305) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces the programmable logic controller (PLC): what it is, why it is used, its types, its architecture and I/O modules, and its role in process control and computer-controlled systems.

## Definition, advantages and capabilities
A **PLC** is an industrial, ruggedized digital computer that reads field inputs, executes a stored user program (typically ladder logic), and drives outputs to control machines and processes. It is designed for harsh environments with opto-isolated I/O.

**Advantages:** reliable and rugged; flexible - logic is changed by reprogramming rather than rewiring; compact compared with relay panels; fast; built-in diagnostics; modular expansion; supports communication and HMI. **Capabilities:** digital logic and sequencing, timers and counters, arithmetic and data handling, analog PID/process control, communication networking, and motion or special-function control.

**Past KTU question:** Define PLC. State its advantages.
**Past KTU question:** Explain capabilities of PLC.

## Types of PLC
- **Fixed (compact / shoe-box):** all I/O in one unit, small I/O count, cheap - for small machines.
- **Modular:** CPU, power supply and I/O modules on a rack or backplane, expandable - for medium to large systems.
- **Rack-based / large:** high I/O capacity, redundancy and high-speed networking.
- By size: micro (< 32 I/O), small, medium and large. PC-based control is also used for soft-PLC applications.

**Past KTU question:** List and explain PLC types.
**Past KTU question:** What are the types of PLC?

## Architecture and I/O modules
The basic blocks are the power supply, CPU, memory (program and data), input modules, output modules and the communication interface, connected by a backplane bus. The scan cycle repeats: **read inputs → execute program → update outputs** (plus housekeeping/communication).

I/O modules include:
- **Digital input:** 24 V DC/AC signals, opto-isolated, with filtering.
- **Digital output:** relay (AC/DC, slow), transistor (DC, fast), triac (AC).
- **Analog input/output:** 4-20 mA, 0-10 V, with ADC/DAC.
- **Special modules:** temperature (RTD/thermocouple), motion, high-speed counter.

**Past KTU question:** Discuss the I/O modules used in PLC.

## PLC in process control
**Process control** maintains variables such as level, temperature, flow and pressure at desired values. In open-loop control the PLC acts on a sequence without feedback; in closed-loop control it reads the process variable, compares it with the setpoint and computes an output with PID logic. A PLC with analog I/O can run a PID instruction directly, display values on an HMI and log trends. Example: a tank-level loop where the level sensor feeds an analog input and the PLC modulates the inlet valve.

**Past KTU question:** Explain process control.

## Computer control system
A computer control system contains the process, sensors/transducers, signal conditioning, an ADC, the control computer, a DAC, actuators and the operator interface. In a direct digital control (DDC) arrangement the computer computes the control output directly; in a supervisory arrangement it sets points for local controllers. The PLC is often the local controller while a PC or server supervises it.

**Past KTU question:** Explain briefly block diagram of a computer control system.

## Quick self-check
1. **What are the three phases of the PLC scan cycle?** Read inputs, execute program, update outputs.
2. **Which output module type is fastest for DC loads?** Transistor output.
3. **What distinguishes a modular PLC from a fixed PLC?** Expandable I/O modules on a rack/backplane.
