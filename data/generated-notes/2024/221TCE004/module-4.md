# Traffic Engineering (221TCE004) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the design and control of at-grade intersections: types of intersections, conflict points, signal design and phasing, roundabout basics, and signs, markings and channelisation.

## Intersections and conflicts

Intersections are where traffic streams cross, merge and diverge – the main source of urban delay and many accidents.

Key points:
- Types: uncontrolled, priority (give-way), signalised, roundabout, grade-separated.
- Conflict points increase with the number of legs: a 4-leg intersection has 32 conflict points (16 crossing, 8 merging, 8 diverging) for two-way traffic; a T-junction has fewer.
- Design aims: minimise conflicts, separate streams, slow speeds, improve visibility.

**Exam tip:** Be able to count or explain conflict points – a classic conceptual question.

## Signal design

Elements: cycle length \(C\), green \(g\), amber \(a\), all-red \(r\), lost time \(L\), saturation flow \(s\).

Relationships:
\[
C = \sum g_i + L, \qquad Y = \sum \frac{q_i}{s_i}
\]

Green split proportional to \(y_i = q_i/s_i\):
\[
g_i = \frac{y_i}{Y}(C - L)
\]

Amber time (for approaching at speed \(v\), deceleration \(d\)):
\[
a = \frac{v}{2d} \quad \text{(plus reaction considerations)}
\]

Pedestrian minimum green:
\[
g_{min} = \frac{\text{crossing distance}}{\text{walking speed}} - \text{amber}
\]

Key points:
- Saturation flow depends on lane width, heavy vehicles, turning movements, grade, parking.
- Degree of saturation \(x = qC/(s g)\) should be < 0.9 for acceptable operation.
- Websters cycle (Module 3) gives the delay-optimal cycle for isolated signals.
- Signal coordination (green wave) reduces stops on arterials.

Tiny example: two-phase, \(y_1=0.35\), \(y_2=0.25\), \(L=10\) s, \(C=60\) s → \(g_1 = 0.35/0.60 \times 50 \approx 29\) s, \(g_2 \approx 21\) s.

## Roundabouts

A roundabout lets traffic circulate around a central island, with entering traffic yielding.

Key points:
- Benefits: fewer severe conflicts (angles reduced), low speed, capacity under moderate flow, no power requirement.
- Design: entry radius, inscribed circle diameter, deflection, entry and circulating widths.
- Capacity models use gap acceptance; circulating flow is the conflicting flow.
- Pedestrian and cyclist treatment matters; multi-lane roundabouts are harder for them.
- Ones-lane vs multi-lane; turbo roundabouts improve lane discipline.

**Exam tip:** Compare a signalised intersection with a roundabout on capacity, delay, safety and cost for different flow levels.

## Signs, markings and channelisation

- **Traffic signs:** mandatory (regulatory), warning, informatory. Should be visible, legible, simple, consistent.
- **Road markings:** lane lines, stop lines, zebra crossings, kerb markings – convey guidance continuously.
- **Channelisation:** islands, medians and painted islands to direct traffic, separate conflicts and protect turning vehicles.
- **Traffic calming:** speed humps, raised tables, chicanes, narrowed lanes.

Key points:
- Retro-reflective materials improve night visibility.
- Sign spacing depends on design speed (perception–reaction plus manoeuvre distance).
- Consistency with driver expectancy improves compliance.

## Grade separation and interchange basics

Where at-grade capacity is exceeded, grade separation removes conflicts.

Key types: diamond, cloverleaf, directional, trumpet, roundabout interchange, SPUI.

Key points:
- Expensive; justified at high volumes or severe safety problems.
- Merge/diverge and weaving segments need adequate length.
- Ramps should be designed for appropriate speeds.

## Quick self-check
1. Signal cycle formula in terms of green times and lost time? — \(C = \sum g_i + L\).
2. What is the main benefit of a roundabout over a signal? — Fewer severe (right-angle/head-on) conflicts and no stops at low flow.
3. Why is channelisation used? — To separate conflicts, guide traffic and protect turning vehicles.
