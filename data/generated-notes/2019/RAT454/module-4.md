# CNC Machines (RAT454) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module surveys the family of CNC machines - pick-and-place, 3D printer, drilling, lathe, 5-axis, milling, laser cutting and grinding - and explains automatic tool changing techniques and their advantages.

## Pick and Place Machine
Used in electronics assembly to place SMD components on a PCB.
- Structure: gantry with an X-Y head, vacuum nozzle, feeder bank, vision camera and conveyor.
- Operation: load the board → pick a component → vision alignment → place → downstream reflow.
- Key points: very high speed (thousands of components per hour), repeatability, feeder types (reel, tray, stick) and correct nozzle selection.

## CNC 3D Printer
- Additive manufacturing: fused deposition modelling (FDM), SLA/DLP resin and SLS.
- Axes: X, Y, Z plus the extruder, driven by G-code (e.g. Marlin firmware).
- Key points: layer height, nozzle temperature, bed temperature, infill and supports.
- G-code examples: `G28` home, `G1 X Y Z E` with feed, `M104 S200` set nozzle temperature.

**Exam tip:** distinguish subtractive (CNC mill) from additive (3D printer) manufacturing.

## CNC Drilling Machine
- Drill head with spindle and quill, peck drilling, multi-spindle options and CNC positioning.
- Cycles: G81 drilling, G83 peck, G84 tapping, G85 boring.
- Applications: hole patterns in plates and PCB drilling.

## CNC Lathe Machine
- A turning centre with a turret; 2-axis or turn-mill with driven tools.
- Operations as described in Module 3: facing, turning, boring, threading, grooving and parting-off.

## 5-Axis CNC Machine
- Three linear axes plus two rotary axes.
- Configurations: trunnion, gantry, nutating head, and head-table.
- Advantages: undercut and complex free-form surfaces, shorter (more rigid) tools, fewer setups and better surface finish.
- Applications: aerospace impellers, turbine blades, medical implants and moulds.
- Key points: CAM is needed for collision checking; RTCP (rotational tool centre point) keeps the tool tip on the programmed path.

## CNC Milling Machine
- Vertical (spindle vertical, table moves) or horizontal machining centres.
- Tools: end mills, face mills, ball mills and slot drills.
- Applications: pockets, profiles, slots and 3D surfaces.

## Laser Cutting CNC Machine
- CO2, fibre or Nd:YAG laser with an optical path, focusing lens and assist gas.
- Advantages: non-contact cutting, a narrow kerf, a small heat-affected zone and high speed on sheet metal; limitations: limited thickness, reflective materials and high capital cost.
- Parameters: power, feed rate, gas pressure and focus position.

## CNC Grinding Machine
- Types: surface, cylindrical, internal and centreless; the wheel is dressed periodically.
- Key points: fine finish and tight tolerance (micrometre range), wheel-wear compensation and coolant.
- Applications: bearing races, shafts and cutting tools.

## Automatic Tool Changing Techniques
- An ATC consists of a magazine (drum, chain or rack) with tool pockets plus a changer arm (single or double arm) that swaps the tool between spindle and magazine.
- Mechanisms: Geneva drive for magazine rotation and pneumatic or hydraulic clamping of the tool taper.
- Tools are identified by the T number and changed by M06; tool-life management tracks usage.
- **Advantages**: reduces idle time, allows complex multi-operation parts in one setup, improves accuracy because the part is not re-clamped, and enables unattended operation.
- **Limitations**: cost, space, maintenance and limited magazine capacity.

**Exam tip:** always give at least three advantages of ATC plus one limitation.

## Quick self-check
1. Give two advantages of a 5-axis machine. - Fewer setups, and complex undercut surfaces can be machined with shorter tools.
2. What is the function of the ATC arm? - To transfer the tool between the spindle and the magazine during an M06 tool change.
3. Which of these CNC processes is additive? - The CNC 3D printer.
