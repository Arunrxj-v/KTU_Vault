# Industrial Hydraulics & Pneumatics (MRT306) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Fluid power circuits are switched and regulated electrically, usually by a PLC. This module covers the electrical devices used, relay and PLC logic, combinational versus sequential design with truth tables and Karnaugh maps, PWM, and the role of automation in modern industry.

## Automation in modern industry

Automation raises productivity, repeats accuracy, improves safety and reduces energy and material waste. In fluid power it replaces manual valve levers with solenoids, relays and PLC logic, enabling sequences, interlocks and closed-loop control that would be impossible manually.

**Past KTU question:** Discuss the importance and necessity of automation in modern industries.

## Electrical devices in fluid power control

- **Push buttons and selector switches** - start/stop, auto/manual.
- **Limit switches and proximity sensors** - cylinder position.
- **Pressure switches** - pressure thresholds.
- **Relays and contactors** - amplify contacts, isolate, latch.
- **Solenoid valves** - convert electrical signals to spool motion.
- **Timers** - delay actions.
- **Sensors** - flow, temperature, level.
- **Pilot lamps** - status indication.

**Past KTU question:** List the electric devices used in the control of fluid power systems.

## Relays, timers and counters

**Relay:** a coil and a set of contacts; energising the coil closes/opens contacts. Used as amplifiers and logic elements. **Timer:** delays a contact action - on-delay or off-delay. **Counter:** counts pulses and switches a contact at the preset.

In a PLC, the same functions are soft elements (internal bits, `TON`, `CTU`), but relays and contactors still switch real power. A PLC output drives a relay coil or solenoid; a relay contact may in turn switch a pump motor.

**Past KTU question:** Define relays and timers; explain how relays, timers and counters are used in PLC-based control circuits; what is the use of relays in PLC?

## Combinational versus sequential logic

- **Combinational** - output depends only on the present inputs (AND, OR, NOT, XOR; adder, multiplexer). No memory.
- **Sequential** - output depends on present inputs *and* past state (latches, flip-flops, counters, timers). Has memory.

Fluid power sequencing is inherently sequential: the next motion depends on which limit switch was last reached. Relays with self-holding contacts, or PLC latches, provide the memory. Design methods are truth tables for combinational logic and state diagrams or step sequences for sequential logic.

**Past KTU question:** Explain how combinational circuits differ from sequential circuits.

## Truth tables and Karnaugh maps

A truth table lists all input combinations and the required output. A **Karnaugh map** arranges the table in Gray-coded cells so adjacent cells differ by one variable; grouping adjacent 1s (groups of 1, 2, 4, 8...) gives a minimised sum-of-products expression.

Example: `Y = (X1 + X2)·X3` is already simple: two contacts in parallel, in series with X3. For `Y = (X1·X2) + X3`, X1 and X2 are in series, in parallel with X3. Karnaugh maps help when the expression is not obvious from the table, minimising the number of relay contacts or ladder elements.

**Past KTU question:** Explain the use of truth tables and Karnaugh maps in designing control logic for fluid power systems - how do they help optimise circuit complexity? Define Karnaugh map and its application in circuit design. Construct ladder logic for given Boolean equations.

## PWM

**Pulse-width modulation** switches a load on and off at a fixed frequency with variable duty cycle `D`. The average value is `Vavg = D·Vsupply` (or average flow for a valve). Advantages: high efficiency (switching devices dissipate little), easy digital control, smooth analog-like output from a switching element, reduced heat, and precise control of proportional valves or motor speed.

**Past KTU question:** Define pulse width modulation and explain its advantages.

## Program entry into a PLC

Methods: ladder diagram entry, instruction list/statement list, function block diagram, structured text, and offline programming with download via serial/Ethernet/USB ports.

**Past KTU question:** Explain briefly any three methods for entering the program into a PLC.

## PID applications in fluid power

Examples: pressure control of a hydraulic press, position control of a servo cylinder, temperature control of hydraulic oil, flow control in a test rig, and level control in a pneumatic tank. A PID adjusts the valve command to hold the measured variable at setpoint.

**Past KTU question:** Explain any two examples of PID application.

## Quick self-check

1. Give one difference between combinational and sequential circuits.
Answer: Sequential circuits have memory (state); combinational outputs depend only on current inputs.
2. What is the average voltage of a PWM signal with 25% duty cycle and 24 V supply?
Answer: 6 V.
3. What does a relay do in a fluid power circuit?
Answer: It isolates and amplifies - a small control signal switches contacts that operate solenoids or motors.
