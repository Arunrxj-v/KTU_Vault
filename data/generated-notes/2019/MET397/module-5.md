# Fluid Power Automation (MET397) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module covers the electrical control layer of fluid power: relays, timers and counters, interfacing with programmable logic controllers (PLCs), and the proportional control of hydraulic systems.

## Relays

- A relay is an electromagnetically operated switch; a coil controls one or more contacts.
- Normally open (NO) and normally closed (NC) contacts isolate the control circuit from the power circuit.
- Relays provide memory (latching) and logic in relay-based hydraulic control panels.
- Advantages: simple, robust, cheap; limitations: bulky for large circuits, slow, contact wear.

**Exam tip:** A self-holding (latching) relay is the memory element behind start/stop circuits.

## Timers

- Pneumatic and hydraulic timers use throttled air or oil to delay switching.
- On-delay timers change state after a set time; off-delay timers hold state after the signal drops.
- Electrical/electronic timers are used with PLCs and solenoids for accurate delays.
- Applications: dwell in a sequence, pressure build-up, lubrication intervals.

## Counters

- Counters register events - strokes, parts or cycles - and switch output after a preset count.
- Mechanical or electronic counters are used; PLC counters reset and compare programmatically.
- Applications: batch counting, cycle monitoring, tool-life counting.

## Interfacing with PLCs

- A PLC has inputs (switches, sensors), a CPU and outputs (relay, transistor or triac) that drive valve solenoids.
- Input and output modules handle voltage levels and isolation; sensors may be discrete or analogue.
- Ladder logic programmed in the PLC replaces relay wiring and allows sequence changes without rewiring.
- Safety devices (emergency stop, guards) should remain hard-wired where required.

## Proportional control of hydraulic systems

- Proportional valves move continuously with an electrical command, giving controlled flow, pressure or direction.
- A proportional solenoid positions the spool against a spring; the stroke is roughly proportional to current.
- Closed-loop control with feedback (position, pressure or force) improves accuracy and compensates for load changes.
- Applications: speed control of presses, injection moulding, mobile hydraulics and testing machines; advantages include smooth control and fewer valves, limitations include steady-state error and heat.

## Integrated example

A PLC-driven press: an operator start button energises a relay, the PLC enables a proportional valve to bring the ram down at controlled speed, a pressure sensor signals the set pressure, a timer holds dwell, and the PLC reverses the valve and counts the stroke before unloading.

## Quick self-check

1. **What is the role of a relay in a fluid power circuit?** To switch valve solenoids or other loads using an isolated control signal.
2. **What distinguishes a proportional valve from a servo valve?** Proportional valves give continuous but less precise control, with higher overlap and lower cost.
3. **Why use a PLC instead of relay logic?** Easier reprogramming, fewer wires, counting/timing built in, and diagnostics.
