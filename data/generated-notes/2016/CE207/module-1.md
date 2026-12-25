# Surveying (CE207) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces the objects and principles of surveying and then covers chain surveying: its equipment, terms, ranging, offsets and plotting. It ends with the computation of areas from offsets.

## Basics
**Definition.** Surveying is the art and science of determining the relative positions of points on, above or near the earth's surface and of representing them on a map or plan.
- **Primary divisions**: plane surveying (earth's curvature neglected - small areas) and geodetic surveying (curvature considered - large areas).
- Classification by object: topographic, cadastral, engineering, city, mine and hydrographic surveys.
- **Principles**: (1) work from the whole to the part; (2) locate a point by measurements from at least two fixed references; (3) choose the simplest and most accurate method; (4) keep independent checks (check lines).
- **Scale**: plans are drawn at large scale; maps at small scale.

## Chain surveying
Chain surveying measures lines and offsets in the field and plots them; it suits fairly open, level ground. Equipment: chain or tape, arrows, ranging rods, pegs, cross-staff or optical square, offset rod and plumb bob.
- A **base line** is the longest line, measured accurately, forming the framework.
- A **check line** connects vertices to verify the framework (e.g., a diagonal of a triangle).
- A **tie line** joins two fixed points or features to fix details.
- Triangles should be well-conditioned: no angle below 30° (ideally near 60°).

**Past KTU question:** Define the terms base line, check line and tie line.

Obstacles in chain survey (river, building, forest) are handled by indirect methods.

## Ranging
Ranging fixes intermediate points on a straight line between two stations.
- **Direct ranging**: with a line of sight, ranging rods are aligned by eye, moving the rod until it appears between the two end rods.
- **Indirect ranging**: used when the ends are not intervisible or an obstacle blocks the line (a hill, a building). Methods include reciprocal ranging (two surveyors on the hill align each other alternately) and ranging around an obstacle.

**Past KTU question:** Define ranging of a survey line and explain indirect ranging.

## Offsets
Offsets are lateral distances from the chain line to the object. They may be perpendicular or oblique; perpendiculars are set with a cross-staff or optical square, or by the 3-4-5 method. Offset positions are recorded in a field book sketch.

## Area from offsets
Offsets are taken at regular intervals along a chain line and the area between the chain line and the boundary is computed.
- **Average ordinate rule**: A = h × sum of ordinates.
- **Trapezoidal rule**: A = h [(y0 + yn)/2 + y1 + y2 + ... + y(n-1)].
- **Simpson's rule** (requires an even number of intervals, i.e., an odd number of ordinates): A = h/3 [(y0 + yn) + 4(odd ordinates) + 2(even ordinates)].

Worked example: h = 10 m, ordinates 1, 3, 5, 2, 4 m.
Trapezoidal: A = 10[(1+4)/2 + 3 + 5 + 2] = 10 × 12.5 = 125 m².
Simpson's: A = 10/3[(1+4) + 4(3+2) + 2(5)] = 10/3 × 35 = 116.67 m².
Simpson's rule is more accurate for curved boundaries because it fits a parabola to three consecutive ordinates.

**Past KTU question:** Compute the area by Simpson's rule and the trapezoidal rule from offsets taken from a chain line.

## Plotting and closing error
Choose a scale, draw the base line, plot the triangles with a compass and scale, and check. If the plotted figure does not close, the closing error is adjusted graphically or by proportional correction.

## Quick self-check
1. **Why is a check line measured?** To detect and correct plotting or measurement errors in the framework.
2. **When is indirect ranging used?** When the ends of the line are not intervisible or an obstacle blocks the line.
3. **Which rule is more accurate for a curved boundary?** Simpson's rule, because it fits parabolic arcs to pairs of intervals.
