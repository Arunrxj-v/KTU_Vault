# CNC Machines (RAT454) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from the machine to the program. It describes the structure of machining and turning centres, tools, tool holders and indexing, axis conventions, the fundamentals of CNC codes, datum and tool-offset setting, incremental versus absolute programming, canned cycles, simple G/M code programming and an introduction to APT.

## CNC Machines and Basic Structures
- **Machining centre**: vertical (VMC) or horizontal (HMC) - bed, column, spindle head, table, saddle, spindle, tool magazine and enclosure.
- **Turning centre**: bed, headstock with chuck, turret, tailstock and cross-slide.
- Structural materials: cast iron, steel weldments, and polymer concrete for damping.

Key points:
- Rigidity and damping decide accuracy under cutting forces.
- Recirculating ball screws and linear guideways reduce friction; servo drives move the axes.

## Tools, Tool Holders and Tool Indexing
- Common tools: end mills, face mills, drills, taps, boring bars, and turning inserts with holders.
- Tool holders: BT/CAT/VT flanges, collet chucks, ER collets, Weldon and Capto.
- Tool indexing: each tool number maps to a magazine pocket; the T code selects it and M06 performs the change through the ATC.
- Tool length and radius offsets are kept in offset registers.

**Exam tip:** distinguish tool offset (length/radius) from work offset (datum).

## Axis Configurations
- The Z axis is always along the spindle axis (tool axis). X is the primary horizontal motion, usually the longest travel; Y is perpendicular to X and Z.
- The right-hand rule gives positive directions: positive motion moves the tool away from the work.
- 3-axis: X, Y, Z. A 4th axis is rotary A (about X) or B/C; 5-axis machines add rotary axes for complex surfaces.
- Lathe axes: X (cross) and Z (longitudinal, along the spindle); an optional C axis indexes the spindle.

## Fundamentals of CNC Codes
Word-address format: N (sequence), G (preparatory), M (miscellaneous), X/Y/Z (coordinates), F (feed), S (spindle speed), T (tool), R (radius) and I/J/K (arc centres).

## Datum and Tool Offset Settings
- Machine datum (home), part/workpiece datum, and program datum (zero point).
- Work offsets G54-G59 store the part zero relative to machine home; G92 is a programmable zero shift.
- Tool length offset G43 with H code compensates for different tool lengths; radius compensation uses G41 (left), G42 (right) and G40 (cancel).

Key points:
- A wrong datum setting causes dimension errors or a crash.
- The datum is established with a touch-off, edge finder or probe.

## Incremental and Absolute Programming
- Absolute (G90): coordinates from the part zero - easy to read and to correct.
- Incremental (G91): coordinates relative to the previous point - handy for repeated patterns and cycles.
- Example: from (10, 10) to (30, 25): absolute X30 Y25; incremental X20 Y15.

## Canned Cycles
Fixed subroutines for repeated operations: drilling G81, peck drilling G83, tapping G84, boring G85/G86, turning roughing G71/G72, finishing G70 and threading G76. Parameters are given by R (clearance), Z (depth), Q (peck), F (feed) and L (repeat count).

## Practical Programming (G and M codes)
```
N10 G21 G90 G54        (metric, absolute, work offset)
N20 T01 M06            (tool change)
N30 G97 S1200 M03      (constant rpm, spindle CW)
N40 G00 X50 Y50 Z5     (rapid)
N50 G01 Z-2 F100       (feed down)
N60 G81 X50 Y50 Z-10 R2 F80   (drill)
N70 G80                (cancel cycle)
N80 M05 M30            (spindle off, end program)
```

## APT Programming
APT (Automatically Programmed Tools) is a high-level, English-like NC language developed at MIT.
- Geometry: `P1 = POINT/25,50,0`, `C1 = CIRCLE/CENTER, P1, RADIUS, 10`
- Motion: `GOTO/P1`, `GOLFT/C1, ON, P2`
- Machining and postprocessor commands: `FEDRAT/100`, `SPINDL/1200, CLW`, `COOLNT/ON`, ending with `FINI`.
- A postprocessor converts the APT output (cutter-location data) into machine-specific G-code.

## Quick self-check
1. Which axis is always along the spindle? - Z.
2. What is the difference between G90 and G91? - G90 uses absolute coordinates from the datum; G91 uses incremental coordinates from the current point.
3. What does an APT postprocessor do? - It converts cutter-location data into the NC code of a specific machine.
