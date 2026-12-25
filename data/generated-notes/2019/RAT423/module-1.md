# PLC and Distributed Control Systems (RAT423) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module starts with classical process-control loops - feedback, feedforward, cascade, ratio and split-range - and the building blocks of computer-controlled systems. It then covers the programmable logic controller (PLC): architecture, types, I/O modules, configuration, the scan cycle, capabilities, selection criteria, communication, power supply, wiring and installation.

## Process control loops
- **Feedback control** - measures the controlled variable, compares it with the setpoint and acts on the error. It is a closed loop and corrects a disturbance only after it affects the process. PID (proportional-integral-derivative) is the standard algorithm.
- **Feedforward control** - measures the disturbance and acts before it reaches the output. It needs a process model, cannot correct unmeasured disturbances, and is usually combined with feedback.
- **Cascade control** - the output of a master (primary) controller becomes the setpoint of a slave (secondary) controller. It suits a fast inner loop inside a slow outer loop.
- **Ratio control** - keeps one variable in a fixed proportion to another, as in fuel-to-air or blending.
- **Split-range control** - one controller output drives two or more final elements over different ranges, e.g. a cooling valve and a heating valve.

Example: in a heat exchanger, temperature is the master loop and steam flow the slave in cascade.

**Exam tip:** Draw the block diagram for each loop; feedback versus feedforward is the most common comparison question.

## Computerized control: basic building blocks
A computer-controlled system consists of sensors and transmitters, signal conditioning, input modules, a controller (computer or PLC), output modules, final control elements and an operator/communication interface. The controller runs cyclically: read inputs, solve the control logic, update outputs, communicate and check diagnostics.

## PLC architecture
A PLC is an industrial digital computer built from:
- **CPU** - processor plus program and data memory.
- **Input modules** - accept field signals.
- **Output modules** - drive actuators.
- **Power supply** - converts mains to internal voltages.
- **Programming device/interface** - laptop or handheld.
- **Backplane/rack** - connects the modules.

**Types:** compact/fixed (integrated I/O), modular/rack (expandable) and PC-based. They differ in I/O capacity, speed and networking.

## I/O modules
- **Discrete (digital) I/O** - on/off signals: switches, limit switches, push buttons, proximity sensors; outputs may be relay, transistor or triac.
- **Analog I/O** - continuous signals: 4-20 mA, 0-10 V, RTD and thermocouple inputs, used for pressure, temperature, level and flow.

Examples: a motor-start push button is a discrete input; a 4-20 mA level transmitter is an analog input; a solenoid valve is a discrete output; a variable-speed-drive reference is an analog output.

## PLC configuration and scan cycle
Configuration sets I/O addresses, ranges, communication and program options, usually in software.

**Scan cycle** (repeated continuously):
1. Read inputs into the input image table.
2. Execute the program using that table.
3. Update outputs from the output image table.
4. Housekeeping - communication and diagnostics.

Scan time is the duration of one cycle and determines response speed. Faster scans suit fast machines; unnecessarily fast scans waste capacity.

## Capabilities and selection criteria
Capabilities: logic, timers, counters, math, sequencing, PID, data handling, communication, HMI and motion (PTO/PWM).

Selection criteria: number and type of I/O, memory, scan speed, communication protocols, environment (temperature, vibration, EMC), power requirements, expandability, software support, cost and spares availability.

## Communication with PC and software
The PLC connects to a PC through serial (RS-232/485), Ethernet or a fieldbus. Software provides programming, download/upload, online monitoring, forcing and diagnostics. The IEC 61131-3 standard defines portable programming languages.

## Power supply, wiring and installation
The power supply must match the mains and the load; use isolation and protection (fuse, surge suppression). Wiring practice: separate power and signal cables, shield analog signals and earth the shield at one end, and label terminals correctly. Installation: mount in a clean, ventilated enclosure with clearance, check earthing and voltage, commission the I/O point by point, and document the result.

## Quick self-check
1. Differentiate feedback and feedforward control. - Feedback acts on the measured error after a disturbance; feedforward measures the disturbance and acts before it affects the output.
2. What is a scan cycle? - The repeated sequence of reading inputs, executing the program, updating outputs and housekeeping.
3. Give an example of an analog input. - A 4-20 mA level or temperature transmitter.
