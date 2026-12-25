# Industrial Process Control (IC401) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

Module 1 introduces industrial process control and the ISA symbology used on P&IDs. It explains how tags identify instruments, loops and functions, and how line, valve, actuator and equipment symbols are drawn. These conventions let engineers read and design a plant drawing without ambiguity.

## Introduction to Industrial Process Control

Industrial process control keeps a process variable at a desired value by measuring it, comparing the measurement with a set point, and adjusting a manipulated variable through a final control element.

- Key terms: controlled variable (PV), set point (SP), manipulated variable (MV), disturbance, and error = SP − PV.
- A feedback loop contains the process, sensor/transmitter, controller and final control element (usually a valve).
- Control improves safety, product quality, energy efficiency and throughput.
- Processes may be continuous, batch or hybrid; the strategy depends on dynamics and safety needs.

**Exam tip:** Be able to sketch a simple feedback loop and label PV, SP, MV and disturbance.

## ISA Standards: Purpose and Scope

ISA-5.1 "Instrumentation Symbols and Identification" defines a standard way to show instruments on flow sheets.

- Purpose: consistent, unambiguous communication between design, operation and maintenance teams.
- Scope: symbols for instruments, signal lines, actuators, valves and equipment, plus tag identification.
- Standards are conventions, not laws: always read the drawing legend.
- Symbols summarise; the instrument index and loop sheets carry the engineering detail.

## Tag Identification: Function and Loop Identification

A tag is made of letters and a loop number. The first letter denotes the measured or initiating variable; the following letters denote the instrument function.

- Example: TIC-101 = temperature (T), indicating (I), controller (C), loop 101.
- Common functions: E element, T transmitter, I indicator, R recorder, C controller, V valve, S switch, A alarm.
- Loop identification: every instrument in one control loop shares the loop number (for example TT-101, TIC-101, TCV-101).
- System identification distinguishes plant areas or units, often with a prefix.

**Exam tip:** Read tags left to right: measured variable first, then function letters, then loop number.

## Instrument Line Symbols

Line symbols show how signals and process connections travel between instruments.

- Solid line: process connection or process piping.
- Dashed line: electrical signal.
- Line with short slashes or ticks: pneumatic signal.
- Special markers (such as small circles) denote capillary tubing; software or data links have their own convention.

**Exam tip:** Never guess a line type from memory alone; check the drawing legend.

## General Instrument or Function Symbols

Instruments are drawn inside a "balloon", and the balloon shape carries location information.

- Plain circle: discrete field-mounted instrument.
- Circle inside a square: shared display or shared control (for example a DCS display).
- Hexagon: computer function.
- Accessible/inaccessible location and panel mounting add further modifiers in the standard.

## Control Valve Body and Actuator Symbols

Valves are drawn as two triangles (a "bowtie"), with the body type and actuator shown by modifiers.

- Body symbols differentiate globe, gate, ball, butterfly and other valve types.
- Actuators include diaphragm, piston, motor and solenoid; a spring-return diaphragm is most common.
- Actuator action shows whether the valve opens or closes on air failure (fail-open, fail-closed, fail-last).
- Self-actuated regulators combine a pressure sensor and actuator without an external controller.

## Primary Element, Heat Transfer, Pump, Compressor and Vessel Symbols

Equipment symbols complete the picture.

- Primary elements include orifice plates, venturi tubes, thermocouples, RTDs and level displacers.
- Heat transfer elements are drawn as exchangers, condensers and reboilers with distinctive outlines.
- Pumps are circles with an arrow, compressors show impeller/casing shapes, and pressure vessels are horizontal or vertical drums.
- Combining these symbols with tags yields a readable P&ID.

## Quick self-check

1. What does TIC-101 mean?
   - Temperature indicating controller in loop 101.
2. Which line symbol typically denotes an electrical signal?
   - A dashed line.
3. What does a circle inside a square indicate?
   - A shared-display or shared-control instrument, such as a DCS interface.
