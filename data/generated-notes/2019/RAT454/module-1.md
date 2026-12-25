# CNC Machines (RAT454) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the foundation of computer numerical control: what NC means, the functions a machine tool must perform, how CNC evolved historically, and what it offers compared with conventional machining. It also describes the machine control unit and the classification of CNC machine tools.

## Numerical Control and Machine Tool Functions
Numerical control (NC) is the automatic control of machine-tool operations by coded instructions - numbers, letters and symbols - stored on a medium and executed by the control unit.

The basic functions of a machine tool are: holding the workpiece, holding the tool, providing relative motion between tool and work, supplying cutting power, and controlling motion (speed, feed, depth of cut).

Key points:
- In NC a part program written in G/M codes is executed by the controller.
- Machine tools demand positioning accuracy, repeatability, rigidity and spindle power.

**Exam tip:** define NC as "automatic control of machine tool operations by coded instructions", then list the machine-tool functions.

## Concept of Numerical Control and Historical Development
- 1940s: John Parsons conceived programmable machining for helicopter rotor-blade templates.
- 1952: MIT, with the US Air Force, demonstrated the first NC milling machine.
- Late 1950s: punched-tape NC machines reached industry; control logic was hard-wired.
- 1960s: direct numerical control (DNC) let a computer distribute programs to machines.
- 1970s: the microprocessor produced computer numerical control (CNC) with memory and software interpolation.
- Later: CAD/CAM integration, adaptive control and open-architecture controllers.

Key points:
- Evolution path: hard-wired NC → soft-wired CNC → DNC and PC-based control.

## Advantages of CNC
- Flexibility: quick reprogramming for different parts.
- Accuracy, repeatability and part consistency.
- Reduced setup and lead time, especially for complex parts.
- Complex contours via 2D/3D interpolation.
- Less dependence on operator skill and less fatigue.
- Better tool utilisation, shorter machining times, easy tool-wear compensation.
- Supports unattended/DNC operation and CAD/CAM integration.

## Limitations of CNC
- High initial investment and maintenance cost.
- Skilled programmers and operators are required.
- Costly spares and the need for preventive maintenance.
- Overkill for very simple parts that a manual machine makes cheaply.

## Features of CNC
- Memory for programs, subprograms and canned cycles.
- Interpolation: linear, circular, helical, spline.
- Tool compensation: length, radius and wear.
- Feed and spindle override, rapid traverse and drip feeding.
- Communication (RS-232, Ethernet, USB), diagnostics, in-cycle editing and DNC.

## The Machine Control Unit (MCU)
The MCU is the brain of a CNC machine. It reads and decodes the part program, performs interpolation and generates position commands for the drives.

Components: the data processing unit (CPU, memory), the control-loop unit (position and velocity control), program storage, and the machine interface - a PLC handling spindle, coolant, lubrication and the tool changer.

Key points:
- Open-loop MCU: stepper motors, no position feedback.
- Closed-loop MCU: encoder or linear-scale feedback for accurate positioning.

## Classification of CNC Machine Tools
- By motion: point-to-point (drilling), straight-cut, contouring/continuous path.
- By feedback: open-loop, semi-closed-loop, closed-loop.
- By number of axes: 2-axis, 3-axis, 4-axis, 5-axis.
- By machine type: lathe/turning centre, machining centre (vertical or horizontal), drill, grinder, EDM, laser, plasma, water jet, press and punch.

## Features of CNC Machining Centres
- Automatic tool changer (ATC) with a drum or chain magazine.
- Automatic pallet changer (APC) for multi-part machining.
- Multi-axis capability and a rigid, powerful spindle.
- Enclosure with coolant and chip management.

## Quick self-check
1. Who developed the first NC milling machine and when? - MIT with the US Air Force, demonstrated in 1952.
2. Give two advantages and two limitations of CNC. - Advantages: flexibility and repeatability; limitations: high cost and the need for skilled personnel.
3. What does the MCU do? - It reads the part program, interpolates and commands the drives and machine functions.
