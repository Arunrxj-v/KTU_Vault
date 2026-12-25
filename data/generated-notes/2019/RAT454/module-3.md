# CNC Machines (RAT454) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module is the practical programming module. It covers the fundamentals of the CNC lathe and its control panel, part-programming techniques, workpiece and tool-setting methods, programming with multiple tools, and a small machine project that uses different cycles.

## Fundamentals of CNC Lathe
- Axes: Z along the spindle (longitudinal) and X radial (diameter control); an optional C axis indexes the spindle and driven tools allow milling on a turning centre.
- Components: headstock with chuck, turret with tool positions, tailstock, bed and ball screws.
- Operations: facing, turning, boring, drilling, grooving, threading, parting-off, knurling and taper turning.
- Cutting speed V = πDN/1000 (m/min), so N = 1000V/(πD).

**Exam tip:** in a turning question, compute spindle rpm from cutting speed - it shows real understanding.

## Familiarization with the Control Panel
- Keys: cycle start, feed hold, emergency stop, axis jog, spindle CW/CCW, coolant, tool change, MDI, edit, auto and handwheel.
- Displays: position (absolute, incremental, distance-to-go), active G-codes, alarms and offset pages.

## Fundamentals of CNC Programming
- Program structure: header (program number), blocks and end (M30).
- Common lathe G codes: G00 rapid, G01 linear, G02/G03 circular, G04 dwell, G20/G21 inch/metric, G28 home, G40/G41/G42 nose-radius compensation, G54 work offset, G70-G76 cycles, G90/G92/G94 turning cycles.
- M codes: M03/M04/M05 spindle, M08/M09 coolant, M06 tool change, M30 end.
- Tool-nose-radius compensation is essential for accurate tapers and arcs.

## Part Programming Techniques
- Sequence: analyse the drawing → identify the datum → select tools → compute coordinates → write blocks → verify with graphical simulation → run.
- Use subprograms and macro variables for families of parts.
- Separate roughing and finishing passes with an allowance.
- Program contours with G42 and proper lead-in and lead-out.

## Workpiece Setting Methods
- Mounting: three-jaw and four-jaw chuck, collet, faceplate, or between centres.
- Establish work zero: G54 with touch-off or probe; face the end and set Z0 on that face; X0 is normally the spindle axis.
- Consider clamping force, support for slender parts, and the tailstock.

## Tool Setting Methods
- Touch each tool on the workpiece and store geometry and wear values in the offset registers.
- Use a tool presetter, an automatic probe, or a skim cut followed by measurement.
- With multiple tools, each has its own offset, so the program can call several tools while sharing one datum.

## Programming with Multiple Tools
```
N10 G21 G54
N20 T0101 M03 S1500     (rough turn)
N30 G00 X60 Z2
N40 G71 U1 R1 P50 Q80 U0.5 W0.2 F0.25
N50 G00 X30
N55 G01 Z-20
N80 X60
N90 G70 P50 Q80
N100 T0202             (finish)
N110 G00 X30 Z2
N120 G01 Z-20 F0.1
N130 T0303 M03 S800    (thread)
N140 G76 P010060 Q100 R50
N150 G76 X27 Z-18 P1000 Q300 F1.5
M30
```

## Project on the Machine using Different Cycles
Turning a stepped shaft: face it, rough it with G71 (U = depth of cut, R = retract; the P-Q blocks hold only the contour), finish with G70, cut the thread with G76, machine a groove with G75 and part off. A milling project can drill with G81 or G73 and mill a pocket with a G02/G03 contour.

**Exam tip:** in G71/G72 the blocks between P and Q describe only the finished contour; U and W are the finishing allowances.

## Quick self-check
1. Which axis is longitudinal on a lathe? - Z, along the spindle.
2. Why use nose-radius compensation? - To correct the geometry of the tool tip so tapers and arcs are accurate.
3. What is the benefit of multi-tool programming? - Roughing, finishing, threading and grooving are done in one setup, each with its own offset.
