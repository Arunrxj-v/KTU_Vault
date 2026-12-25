# Advanced Manufacturing Technology (ME306) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module explains interpolation using the DDA integrator, the fundamentals of NC part programming, the structure of the APT language, and practical programming of turning, drilling and machining centres including five-axis machining.

## DDA integrator
The digital differential analyser (DDA) is a digital implementation of integration. It consists of an accumulator register and an increment register for each axis. On each clock pulse the increment is added to the accumulator; when the accumulator overflows, an axis pulse is generated.
By feeding the same clock to two axes with increments proportional to their velocity components, the DDA draws a straight line. Changing the increments continuously produces circular and parabolic interpolation.
**Linear interpolator:** increments are the constant axis velocity components; the overflow rate gives motion proportional to the total length.
**Circular interpolator:** the increments are computed from the instantaneous coordinates using the parametric sine/cosine relations, so the path follows a circle around the centre.
**Exponential deceleration:** as the final point is approached, the commanded feed rate is reduced exponentially to avoid overshoot and to stop accurately.
A complete interpolator combines the integrators, a feed-rate control, and sign logic for quadrant selection.
**Exam tip:** The DDA is an integrator, not a solver - the overflow pulse represents the integrated output.

## NC part programming fundamentals
NC programming is the sequence of instructions that moves the tool and controls the machine. Manual programming is done directly in a code format; computer-aided programming uses a language such as APT that is translated into machine code.
The program is built from **blocks**, each containing a **sequence number** (N), **preparatory functions** (G - for example G01 linear interpolation, G02 circular clockwise), **dimension words** (X, Y, Z coordinates), a **speed word** (S spindle speed), a **feed word** (F), a **tool word** (T) and **miscellaneous functions** (M - for example M03 spindle clockwise, M08 coolant on).
**NC coordinate systems:** axes are defined by the machine's geometry - the spindle axis is normally Z, with X and Y in the table plane. Right-hand rule applies. In incremental programming each block is relative to the previous point; in absolute programming coordinates are from a fixed datum.

## APT language
APT (Automatically Programmed Tools) is a symbolic language. Its structure is:
- **Geometry statements:** define points, lines, circles and planes, for example `P1 = POINT/25, 50, 0` or `C1 = CIRCLE/CENTER, P1, RADIUS, 20`.
- **Motion statements:** command the tool, for example `GOTO/P1`, `GODLTA/0, 0, -10` or `GOFWD/(C1), ON, (L2)`.
- **Postprocessor statements:** machine-dependent commands such as `SPINDL/1200, CLW`, `FEDRAT/150` and `COOLNT/ON`.
- **Compilation control statements:** control the APT run, for example `PARTNO`, `MACHIN`, `FINI`.

## Programming exercises
Turning programs use a single-point tool to machine profiles: G95 feed per revolution, G01 profile moves, G28 tool return. Drilling programs use canned cycles such as G81 (drill), G83 (peck drill) with R plane and depth. Machining centres combine milling, drilling and tapping with tool changes (M06) and multiple work offsets.
Five-axis machining adds two rotary axes (one to tilt the tool, one to rotate the work or spindle), which allows undercuts, deep pockets, impeller blades and complex free-form surfaces at a single setup.
**Exam tip:** In the exam, include a short G-code exercise - the KTU syllabus explicitly requires at least one programming exercise in the end-semester paper.

## Quick self-check
1. What generates an axis pulse in the DDA?
   - Overflow of the accumulator after adding the increment.
2. What does G02 command?
   - Circular interpolation in the clockwise direction.
3. Why is five-axis machining used?
   - To reach complex surfaces and undercuts in one setup with short tools.
