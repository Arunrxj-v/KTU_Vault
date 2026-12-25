# Process Control Instrumentation (IC308) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the vocabulary and structure of automatic process control: what a process is, why it must be controlled, how a loop is drawn, how performance is judged, and how the final element acts on the process.

## Process and process control
A **process** is an operation that transforms inputs into outputs, such as a heated tank or a distillation column. **Process variables** are the quantities measured or manipulated: the controlled variable (for example temperature), the manipulated variable (steam valve position), disturbance variables (feed changes) and the set point.

Process control is needed for safety, product quality, efficiency, environmental compliance, stability and reduced human effort. Basic control actions are on/off, proportional, integral, derivative and their combinations, used in feedback or feedforward schemes.

The **block diagram** is: set point → comparator (error) → controller → final control element → process → sensor/transmitter → back to the comparator. The error is e = SP - PV.

## Control system evaluation
**Objectives:** keep the controlled variable at set point despite disturbances, reach a new set point quickly and stay stable.

**Evaluation criteria** are stability (no sustained oscillation), accuracy (steady-state error), speed of response (rise time, settling time), overshoot, decay ratio (a quarter-amplitude ratio is a common target), oscillation frequency and cost. A step input is the standard test, and the response is described by rise time, peak time, peak overshoot, settling time and steady-state error.

## Final control operation
**Signal conversion** covers analogue (4-20 mA, 0-10 V) and digital signals, A/D and D/A conversion, and I/P or P/I converters. **Actuators** may be electric, pneumatic or hydraulic, trading speed, force and simplicity. **Control elements** are mechanical and electrical valves (globe, ball, butterfly), dampers, heaters and pumps. The final control element is often the slowest and most nonlinear part of the loop.

## Controller principles
**Process characteristics** include process gain K, time constant τ and dead time θ, with self-regulating or non-self-regulating behaviour, and capacity and resistance. Plotted against time after a step, they give the process reaction curve.

**Control system parameters** are proportional band (PB = 100/Kp %), integral time (reset) and derivative time (rate). Tuning means choosing these to match the process dynamics.

## Quick self-check
1. **What is the error signal?** e = set point - measured variable.
2. **What does a quarter-amplitude decay ratio mean?** Each oscillation is one quarter the size of the previous one.
3. **What is dead time?** A pure delay before the process output begins to respond.
