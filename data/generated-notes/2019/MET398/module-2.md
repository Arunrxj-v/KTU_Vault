# Advanced Numerical Controlled Machining (MET398) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module explains how NC systems are controlled: the classification of control systems, open and closed loops, input devices such as encoders and interpolators, standard CNC features and controllers, direct numerical control, process monitoring and adaptive control.

## Classification of CNC control systems

- Point-to-point (positioning) systems move to defined positions without controlling the path; used for drilling and punching.
- Straight-cut systems control motion along one axis at a time; contouring (continuous path) systems control two or more axes simultaneously.
- Open-loop systems use steppers without feedback; closed-loop systems use feedback for position and velocity.
- Hybrid (semi-closed) loops measure on the motor or screw rather than the table.

**Exam tip:** Open loop is cheaper but loses accuracy with load and wear; closed loop corrects for errors.

## Open and closed loop systems

- Open loop: controller sends pulses to a stepper motor; no verification of actual position; accuracy depends on the mechanism.
- Closed loop: an encoder or resolver measures the slide position and the controller corrects the error; it gives better accuracy and higher speeds.
- Velocity feedback via a tachometer damps the response.
- Servo drives with closed loops are standard on modern machining centres.

## Machine tool system devices - encoders and interpolators

- Encoders (incremental or absolute) convert position into digital signals; resolvers and linear scales are alternatives.
- Interpolators generate intermediate points between programmed coordinates for straight lines, arcs and circles (linear and circular interpolation).
- The interpolator feeds the axis drives in a coordinated way, maintaining the programmed path and feed rate.
- Other devices: tool offset registers, backlash compensation, pitch error compensation.

## Features of CNC systems

- Canned cycles, tool radius and length compensation, fixture offsets, subroutines, scaling, rotation, mirroring and drip feeding.
- Graphic simulation, display of position and alarms, and communication via RS-232, USB or Ethernet.
- Block processing modes (single block, dry run, optional stop) and feed/speed overrides.
- Safety features: soft limits, hard limits, emergency stop, interlocks.

## Direct Numerical Control (DNC)

- DNC distributes part programs from a central computer to several machine tools, replacing tape.
- Behind-the-reader (BTR) DNC feeds the control at read speed; behind-the-tape (BTM) simulates the tape reader.
- Modern DNC also handles program management, version control and data collection.
- Advantages: central storage, quick program changes, less tape handling; disadvantages: dependence on the network.

## Standard controllers and general programming features

- Common controllers: Fanuc, Siemens Sinumerik, Heidenhain, Mitsubishi, Haas.
- Standard G-codes (G00 rapid, G01 linear, G02/G03 circular, G17-G19 planes, G20/G21 units, G54-G59 work offsets) and M-codes (M03/M04 spindle, M05 stop, M06 tool change, M08 coolant, M30 end).
- Fixed cycles (drilling, tapping, boring) simplify repetitive programs.
- Macro programming and parametric programming extend the language.

## Computer process monitoring and control

- Sensors monitor spindle load, vibration, temperature, tool wear and tool breakage.
- Data are logged and displayed, enabling alarms and predictive maintenance.
- In-process gauging feeds back to the controller for size correction.
- Integration with plant systems enables traceability and OEE analysis.

## Adaptive control systems

- Adaptive control (AC) adjusts feed and speed during cutting to keep a constraint (force, power, torque, vibration, tool wear) at an optimum.
- Adaptive control with optimisation (ACO) maximises material removal rate; adaptive control with constraints (ACC) holds a safe limit.
- Benefits: shorter cycle times, longer tool life, fewer broken tools and smoother cuts in varying material conditions.
- It needs reliable sensors and a control model; cost and complexity limit its use.

## Quick self-check

1. **Which system type uses feedback for position?** Closed-loop CNC.
2. **What is the role of the interpolator?** To generate the intermediate path points between programmed coordinates.
3. **What does adaptive control adjust?** Feed and speed to keep a process constraint at its optimum.
