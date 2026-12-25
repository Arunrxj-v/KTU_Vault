# Plc & Data Acquisition Systems (MRT305) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Computers entered industrial control to provide calculation, logging and supervisory functions that relay and analog controllers could not. This module covers the computer-control block diagram, direct digital control (DDC), data loggers and SCADA.

## Computer control system

A computer control system has four functional blocks:

1. **Process** - the plant with sensors and actuators.
2. **Interface** - A/D and D/A conversion, signal conditioning, digital I/O.
3. **Computer/controller** - executes the control algorithm, alarms, logging and operator interface.
4. **Operator and peripherals** - display, keyboard, storage, printers.

The computer periodically samples the process, computes control outputs and writes them back. Sampling period and computational delay are critical - they add dead time to the loop and reduce achievable bandwidth.

**Past KTU question:** Explain the functional block diagram of a computer control system.

## Why computers in control?

- Programmable and flexible control algorithms.
- Advanced algorithms (adaptive, model predictive, optimal).
- Data logging, trending and reporting.
- Alarm handling and operator display.
- Coordination of many loops and recipes.
- Communication with business systems.

**Past KTU question:** What is the need of a computer in a control system?

## Direct digital control (DDC)

In DDC the computer directly computes and outputs the control signal to the final control element, replacing analog PID controllers. Structure: process -> sensors -> A/D -> digital PID (or other law) -> D/A -> actuator -> process, with an operator station.

A digital PID is

`u[k] = Kp e[k] + Ki Ts Σe + (Kd/Ts)(e[k]-e[k-1])`.

**Advantages over conventional analog control:**

- Many loops on one computer, with easy algorithm changes.
- Exact, drift-free digital calculation (no analog component tolerance).
- Advanced control, alarms, logging and display integration.
- Easy setpoint and tuning changes, and recipe management.
- Reduced wiring and hardware count.

**Merits:** flexibility, accuracy, cost per loop, data availability, integration.

**Limitations:** a single point of failure unless redundant; software complexity and cyber risk; requires skilled personnel; sampling and computation delay; vulnerability to power and network problems.

**Past KTU question:** Explain the DDC structure with a neat diagram and compare the advantages of DDC over conventional analog systems; describe merits and limitations of DDC.

## Data logger

A data logger is an instrument or computer function that automatically records process data over time - analog/digital channels, timestamps, storage, and often alarm limits and reports. Modern loggers are standalone modules with flash storage and Ethernet, while PLC/SCADA historians log tags to databases. Example: logging temperature, pressure and flow from a boiler every second to detect trends and support maintenance.

**Past KTU question:** Explain data logger in computer control.

## SCADA operation

SCADA (Supervisory Control and Data Acquisition) consists of field devices (PLCs/RTUs), a communication network, a supervisory server and HMI clients. Operation:

1. Poll field devices or receive events (report by exception).
2. Update the tag database.
3. Evaluate alarms and log history.
4. Display to operators, who issue commands.
5. Pass commands back to controllers, which retain local safety interlocks.

Because SCADA is supervisory, the PLC keeps the loop running if communication fails - a key design principle.

**Past KTU question:** Explain the operation of SCADA.

## Quick self-check

1. What is DDC?
Answer: Computer-based direct control of a process, where the computer computes and outputs the control signal to the final element.
2. Give two advantages of DDC over analog control.
Answer: Flexible algorithms and drift-free digital computation, plus logging and integration.
3. What is a data logger?
Answer: A system that automatically records process data with timestamps over time.
