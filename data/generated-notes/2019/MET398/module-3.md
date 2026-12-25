# Advanced Numerical Controlled Machining (MET398) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module covers NC part programming: coordinate systems and axes, the structure of a part program, programming codes, manual programming for 2- and 3-axis systems and turning centres, tool nose radius compensation, tool offsets, do loops, subroutines and fixed cycles.

## Axis identification and coordinate systems

- Axes follow the right-hand rule: Z along the spindle, X the principal cross axis, Y completing the set; rotary axes are A, B and C.
- The machine zero is fixed by the builder; the workpiece zero is set by the programmer/operator using work offsets.
- Absolute positioning (G90) uses coordinates from zero; incremental positioning (G91) uses distances from the current point.
- Cartesian coordinates and polar coordinates can both be programmed on many controls.

**Exam tip:** On a lathe, X is the diameter or radius (depending on the control) and Z is along the spindle axis.

## Structure of a CNC part program

- Typical blocks: program number, preparatory code, coordinates, feed, speed, tool, miscellaneous code and end of block.
- A block might read: `N10 G01 X50.0 Y25.0 F200 S1200 T01 M03`.
- Blocks are executed in order; modal codes stay active until changed.
- Comments and program headers/safety blocks improve readability and safety.

## Programming codes and functions

- G-codes define motion and machine modes; M-codes handle spindle, coolant, tool change and program control.
- Feed is in mm/min or mm/rev (G94/G95); spindle speed can be direct rpm or constant surface speed (G96) on lathes.
- Tool length and radius offsets are entered in offset tables and activated by G43/G44 and G41/G42.
- Canned cycles (G81 drilling, G84 tapping, G76 boring, G71/G70 turning cycles) reduce program length.

## Programming for 2- and 3-axis control systems

- 2-axis programming handles profiles in one plane (X-Y, X-Z or Y-Z); 3-axis adds depth with the third axis moving independently.
- Tool path planning must consider cutter diameter, approach and retract, and clearance.
- Circular interpolation needs the end point and either the centre (I, J, K) or the radius (R).
- Simulation verifies gouges and collisions before running.

## Manual part programming for a turning centre

- Program the profile in X (diameter) and Z; use G71 rough turning, G70 finishing, G72 facing and G74/G75 grooving/parting cycles.
- Set the tool offsets for each turret station; use constant surface speed for facing and turning.
- Consider spindle direction, coolant, tailstock and bar handling.
- Threading uses G76 or G33 with pitch and depth parameters.

## Tool nose radius compensation and tool offsets

- The tool nose has a radius, so a sharp programmed corner is cut incorrectly on tapers and arcs; G41 (left) and G42 (right) compensate.
- For a turning tool, the tool tip direction number tells the control where the radius centre is relative to the tip.
- Tool length offsets correct for different tool lengths (G43); wear offsets correct small changes.
- Without compensation, taper error and undercutting occur; with it, the programmed contour is the finished profile.

## Do loops, subroutines and fixed cycles

- Do loops repeat a block sequence with parameters (e.g. hole patterns on a grid).
- Subroutines (M98/M99 or L/G codes) are called for repeated features such as a bolt circle.
- Fixed/canned cycles store a drilling or tapping operation with its parameters; they shorten programs and reduce errors.
- Macro variables allow parametric part families.

## Manual programming of simple parts

A typical program for a plate with four holes: safety block, tool change, spindle start, position over first hole, drilling cycle with depth, repeat positions, retract, coolant off, spindle stop, return home and M30. Always verify with graphics and a dry run.

## Quick self-check

1. **What does G41 do?** Tool radius compensation to the left of the programmed contour.
2. **What is the difference between G90 and G91?** Absolute versus incremental positioning.
3. **Why use a canned cycle?** It compresses a repeated machining operation into one block with parameters.
