# EMBEDDED SYSTEMS (ECT342) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This opening module establishes what "embedded" means: a computing system dedicated to a particular function inside a larger product. It contrasts such systems with general-purpose computers, sketches their historical development, classifies them in several ways and catalogues the application domains where they dominate. The closing topics - characteristics and quality attributes - supply the vocabulary used to judge an embedded design.

## Definition of Embedded System
An embedded system is a computer system with a dedicated function inside a larger system, combining hardware and software (and often mechanical parts). Its program is usually fixed at manufacture or updated rarely, and it must respond to events from its environment within deadlines.

- Application-specific: not intended to be programmed by the user.
- Interacts with the world through sensors and actuators.
- Constrained in cost, power, size and memory.
- Frequently real-time, and often expected to run unattended for years.

## Embedded Systems vs General Computing Systems
- **Purpose:** a general computer runs whatever software is loaded; an embedded system is designed for one job.
- **Resources:** desktops have abundant RAM, storage and cooling; embedded systems work with kilobytes and microwatts.
- **Performance metric:** throughput and user latency for desktops; worst-case response time, cost and energy for embedded.
- **User interface:** full keyboard and monitor versus a few buttons, LEDs, or nothing.
- **Failure consequences:** an inconvenience versus physical danger (medical, automotive).
- **Software:** a general OS with drivers and applications versus a bare-metal loop or an RTOS running one application.

**Exam tip:** Present the comparison as a short table with one row per dimension - it reads well and covers the marks.

## History of Embedded Systems
- 1960s: the Apollo Guidance Computer, one of the first true embedded flight computers.
- 1971: the Intel 4004, the first commercial microprocessor, enabled programmable controllers.
- 1970s-80s: 8-bit microcontrollers appear in appliances, automotive ECUs and industrial controllers.
- 1990s: 16/32-bit cores, RTOSs and networking; mobile phones and PDAs spread.
- 2000s: SoCs, low-power ARM, wireless (Bluetooth, Wi-Fi, ZigBee) and the Internet of Things.
- Today: billions of devices, from wearable sensors to automotive ADAS.

## Classification
- **Complexity:** small (microcontroller, no OS), medium (microcontroller + RTOS), large/sophisticated (application processor + full OS).
- **Real-time behaviour:** hard, firm, soft.
- **Functionality:** stand-alone, networked, mobile, real-time, robotics, data-processing.
- **Processor class:** microcontroller-based, DSP-based, SoC/FPGA-based.

## Major Application Areas
- **Automotive** - engine management, ABS, airbag, infotainment, EV battery management.
- **Consumer** - washing machines, cameras, set-top boxes, wearables.
- **Medical** - pacemakers, ventilators, imaging, insulin pumps.
- **Industrial** - PLCs, motor drives, metering, machine vision.
- **Telecom and networking** - routers, base stations, phones.
- **Aerospace and defence** - avionics, missile guidance, satellites.
- **Smart infrastructure** - smart meters, traffic control, building automation.

## Purpose of Embedded Systems
- **Data collection** - acquire and preprocess sensor data.
- **Data communication** - packet handling and protocol conversion.
- **Data processing** - signal processing and control algorithms.
- **Control** - closed-loop actuation (the classic thermostat or motor controller).
- **User interface** - display and input handling.
- **Monitoring** - supervision and alarming.

## Characteristics and Quality Attributes
Characteristics: single-function focus, tightly constrained, reactive, hardware-coupled, often real-time, and designed for mass production.

Quality attributes:
- **Dependability:** reliability (MTBF), availability = MTBF/(MTBF + MTTR), maintainability, safety, security.
- **Predictability:** bounded worst-case execution time, deterministic scheduling.
- **Efficiency:** energy per operation, code size, bill-of-materials cost.
- **Testability and debug support:** observability, JTAG, trace.
- **Scalability and upgradability:** field update capability.

**Exam tip:** Keep the three "ilities" distinct: reliability = works as long as possible; availability = works when you need it; safety = no harm when it fails.

## Quick self-check
1. *Is a laptop an embedded system?* - No: it is general-purpose, though it contains many embedded controllers.
2. *What is a firm real-time system?* - One where a late result is useless but not a failure (e.g. a dropped video frame).
3. *Define availability.* - Uptime/(uptime + down time) = MTBF/(MTBF + MTTR): the fraction of time the system is operational.
