# EMBEDDED SYSTEMS (EC308) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces what an embedded system actually is, how it differs from a general-purpose computer, and where such systems are used. It traces the historical evolution of embedded computing and classifies systems by function and complexity. The final part concentrates on the characteristics and quality attributes that separate a good embedded design from a merely working one.

## Definition of an Embedded System
An embedded system is a combination of computer hardware and software - and possibly mechanical or other parts - designed to perform a specific function within a larger system. It is "embedded" because it is a component of a bigger product rather than a general-purpose machine in its own right.

- It is dedicated to a specific application, with a fixed or tightly constrained program.
- It usually has real-time constraints: responses must arrive within defined deadlines.
- It interacts with the physical world through sensors and actuators.
- Resources (memory, power, processing) are deliberately limited to reduce cost.

**Exam tip:** Always mention that the embedded computer is *hidden inside* the larger system and is constrained by power, size and cost.

## Embedded Systems vs General Computing Systems
A general-purpose computer (desktop, laptop, server) runs arbitrary user applications and is judged by speed, capacity and flexibility. An embedded system runs one fixed application and is judged by whether it meets its deadline, cost and power budget.

- **Function:** general-purpose machines are programmable for many tasks; embedded systems are application-specific.
- **Constraints:** embedded designs are dominated by cost, size, power and timing; general computers by performance.
- **Operating environment:** embedded systems often run unattended for years, sometimes in harsh conditions.
- **Reliability:** a crash on a desktop is an inconvenience; a crash in an embedded controller can be dangerous.
- **User interface:** often none or minimal (buttons, LEDs) versus a full keyboard and display.

**Exam tip:** Contrast on the axes of "application specificity" and "constraints", not just on physical size.

## History of Embedded Systems
- Early roots: the Apollo Guidance Computer (1960s) and the first microprocessors (Intel 4004, 1971) made small dedicated computers possible.
- 1980s: single-board controllers appeared in industrial automation, washing machines and engine control units.
- 1990s: microcontrollers became cheap and ubiquitous; real-time operating systems became common.
- 2000s onward: networking, low-power ARM cores and system-on-chip integration moved embedded systems into almost every device.

## Classification
Common ways to classify embedded systems:

- **By complexity:** small (8-bit microcontroller, no OS), medium (16/32-bit with an RTOS), sophisticated (32/64-bit with a full OS and networking).
- **By function:** stand-alone, real-time (hard or soft), networked, mobile.
- **By performance:** low-end, mid-range, high-end.

**Exam tip:** "Hard real-time" means a missed deadline is a failure (airbag); "soft real-time" means a missed deadline only degrades quality (video playback).

## Major Application Areas and Purpose
- **Consumer electronics:** washing machines, microwave ovens, cameras, smart TVs.
- **Automotive:** engine control units, ABS, airbags, infotainment.
- **Medical:** pacemakers, infusion pumps, patient monitors.
- **Industrial:** PLCs, robots, motor drives.
- **Communication:** routers, modems, mobile phones.
- **Aerospace and defence:** avionics, guidance systems.

The *purpose* of an embedded system is to provide a dedicated, reliable, cost-effective function - data collection, control, communication, signal processing or user interface - usually with minimal human intervention.

## Characteristics and Quality Attributes
Characteristics: dedicated functionality, reactive operation, resource-constrained, often real-time, hardware-software co-design.

Quality attributes (the "ilities"):
- **Reliability and dependability:** probability of correct operation, often quantified as MTBF.
- **Safety:** freedom from unacceptable risk; often certified to standards.
- **Availability:** uptime / (uptime + downtime).
- **Maintainability and testability:** ease of diagnosing and repairing.
- **Power efficiency and unit cost.**
- **Timeliness / predictability:** bounded worst-case response time.

**Exam tip:** Distinguish *reliability* (keeps working), *safety* (fails without harm) and *security* (resists attack) - a classic short-answer question.

## Quick self-check
1. *Define an embedded system.* - A dedicated computer built into a larger system to perform a specific function, usually under real-time and resource constraints.
2. *Give two differences between embedded and general-purpose computing.* - A fixed single application and tight cost/power/timing constraints, versus arbitrary programs with a performance focus.
3. *What is a hard real-time system?* - One where missing a deadline is a system failure, not merely a quality degradation.
