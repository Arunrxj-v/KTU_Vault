# Advanced Numerical Controlled Machining (MET398) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

Manual programming becomes slow for complex geometry, so computer-aided part programming is used. This module covers the tools for computer-aided NC programming, the APT language, canned cycles, generation of NC programs from CAD/CAM systems, and the design and implementation of post processors.

## Tools for computer aided part programming

- CAD geometry is the input; CAM software creates toolpaths from it.
- Tools include feature recognition, parametric modelling, gouge checking, simulation and toolpath optimisation.
- Programming languages such as APT and COMPACT II were early text-based tools; modern CAM is interactive and graphical.
- The output is a cutter location (CL) file that is post-processed into machine-specific NC code.

**Exam tip:** The chain is CAD model - CL data - post processor - NC program.

## Computer aided NC programming in APT language

- APT (Automatically Programmed Tools) describes geometry and motion with English-like statements.
- Geometry statements define points, lines and circles, e.g. `P1 = POINT/25, 50, 0` and `C1 = CIRCLE/CENTER, P1, RADIUS, 10`.
- Motion statements include `GOTO`, `GODLTA` and `GO/ON, PAST, TANTO` with a drive surface, part surface and check surface.
- Postprocessor and machine statements (`PPRINT`, `FINI`) finish the program; APT is independent of any machine.

## Use of canned cycles

- APT and CAM systems support cycles such as DRILL, TAP, BORE and POCKET with parameters for depth, feed and clearance.
- Canned cycles reduce program size and coding errors and are expanded by the processor.
- They are especially useful for repeated features - hole grids, bolt circles and patterns.
- The post processor translates them into the machine's own fixed cycles or explicit blocks.

## Generation of NC programs through CAD/CAM systems

- Create or import the part model, choose the machine and stock, define tools and operations.
- Select the machining strategy (roughing, finishing, drilling), generate the toolpath, simulate, and check remaining material.
- Post-process to the specific controller, then transfer the program to the machine.
- Advantages: complex 3-D surfaces, fewer errors, faster programming, reuse of proven machining strategies.

## CNC post processors

- A post processor converts CL data into the dialect of a particular CNC controller (Fanuc, Siemens, Heidenhain).
- It handles G/M code formats, modal states, cycle syntax, tool changes, rotary axes and machine-specific peculiarities.
- Features: configurable templates, machine kinematics and limits, coolant and spindle logic, output of subprograms and comments.
- Design involves mapping generic motion to machine axes, validating with a machine simulation and testing on the machine before production.

## Implementation workflow

1. Model the part.
2. Select machine, stock, fixture and tools.
3. Generate and simulate the toolpath.
4. Post-process.
5. Verify with control simulation and a dry run.
6. Prove the first part, measure and adjust.

## Quick self-check

1. **What is CL data?** Cutter location data - the toolpath output before post-processing.
2. **What does a post processor do?** Converts generic CL data into code for a specific CNC controller.
3. **Why is APT important historically?** It was an early, machine-independent NC programming language.
