# Cadcam (221TME008) - Module 3
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
CAM turns a CAD model into machine instructions. This module covers NC part programming, the structure of CNC machine tools, tool-path generation and the process parameters that determine productivity and surface quality.

## NC and CNC fundamentals
Numerical control (NC) controls machine motions from coded instructions; computer numerical control (CNC) adds a stored-program computer and enables editing, interpolation and communication.

Motion types:
- point-to-point positioning
- straight-line (linear interpolation)
- contouring (circular and other interpolation)

Machine axes include linear (X, Y, Z) and rotary (A, B, C) axes, referenced to a machine coordinate system and part workpiece offsets.

**Exam tip:** Distinguish open-loop stepper-driven NC from closed-loop CNC with position feedback on each axis.

## Manual part programming
A program is a sequence of blocks. Typical structure:

`N10 G21 G90 G54 ;`
`N20 T01 M06 ;`
`N30 S1200 M03 ;`
`N40 G01 X50 Y25 F150 ;`
`N50 G02 X80 Y25 I15 J0 ;`
`N60 M30 ;`

- `G` codes: preparatory functions such as `G00` rapid, `G01` linear, `G02/G03` circular interpolation, `G90` absolute, `G21` metric.
- `M` codes: machine functions such as spindle on/off and tool change.
- `F`, `S`, `T`: feed, speed and tool selection.

**Exam tip:** Know the common G-codes by heart, and remember `I`, `J` give the arc centre offsets for `G02/G03`.

## CNC machine structure and tooling
A CNC machine comprises the machine structure, spindle, feed drives with ball screws and servomotors, tool magazine and changer, feedback devices and the controller.

Lathes use mostly X-Z axes; milling machines use X-Y-Z (and often a fifth axis). Tool selection considers material (HSS, carbide, coated inserts), geometry and the operation (roughing versus finishing).

**Exam tip:** Rigidity, thermal stability and backlash-free drives are the three structural requirements usually asked for.

## Tool-path generation and machining parameters
CAM software computes cutter paths from the model. Key ideas:

- Cutter location (CL) data versus NC code post-processing.
- Roughing removes bulk material; finishing controls surface and tolerance.
- Tool radius compensation (`G41/G42`).
- Collision checking against fixture and clamp.

Cutting speed: `v = π D N / 1000` (m/min), feed per tooth: `f = f_z z N` (mm/min). Material removal rate: `MRR = a_p * a_e * f` for milling.

Tiny example: `D = 20 mm`, `N = 3000 rpm` gives `v ≈ 188 m/min`.

**Exam tip:** Higher cutting speed is not always better - tool life falls sharply with speed (Taylor's tool-life equation `v T^n = C`).

## Quick self-check
1. What does `G01` command? Linear interpolation at a programmed feed rate.
2. Which code performs circular interpolation clockwise? `G02`.
3. What is post-processing in CAM? Converting neutral CL data into machine-specific NC code for a particular controller.
