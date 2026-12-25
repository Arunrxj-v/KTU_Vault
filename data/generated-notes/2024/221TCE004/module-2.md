# Traffic Engineering (221TCE004) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers traffic studies: volume counts, speed studies, origin–destination surveys, parking studies and accident analysis – how data is collected and what it is used for.

## Traffic volume studies

Volume studies count vehicles passing a point or section.

Methods:
- **Manual counting** – accurate, flexible, expensive for long periods.
- **Automatic counters** – pneumatic tubes, inductive loops, radar, video/AI counters.
- **Moving observer method** – measures flow and travel time along a route.

Presentation: average daily traffic (ADT), average annual daily traffic (AADT), peak hour factor (PHF), hourly patterns, directional distribution.

\[
PHF = \frac{\text{hourly volume}}{4 \times \text{peak 15-min volume}}
\]

Tiny example: hourly volume 1,600 and peak 15-min 450 → PHF = 1600/(4×450) = 0.89.

Uses: capacity analysis, signal design, road classification, pavement design, accident analysis.

**Exam tip:** Explain the moving observer method formula: \(q = \frac{X + Y}{t_a + t_w}\) where \(X\) = vehicles met while travelling opposite, \(Y\) = vehicles overtaking minus overtaken, \(t_a\)/\(t_w\) = travel times against/with the stream. (Sign conventions vary between textbooks – state yours.)

## Speed studies

Speed types:
- **Spot speed** – at a point (used for design, speed limits, enforcement).
- **Running speed** – distance/average running time.
- **Journey speed** – includes stops: distance/total journey time.
- **Time-mean speed** – arithmetic mean of spot speeds.
- **Space-mean speed** – harmonic mean, more appropriate for traffic flow: \(\bar{v}_s = \frac{n}{\sum 1/v_i}\).

Presentation: cumulative frequency curves give 15th percentile (lower limit), 50th (median), 85th (upper design speed), 98th percentile.

Key points:
- The 85th percentile speed commonly guides speed limits.
- Speed dispersion indicates accident potential.
- Use radar, loop detectors, or stopwatch/enoscope methods.

Tiny example: speeds 40, 50, 60 km/h → time-mean 50, space-mean = 3/(1/40+1/50+1/60) ≈ 48.6 km/h.

## Origin–destination (O–D) studies

O–D studies determine where trips begin and end, and their routes.

Methods: roadside interviews, licence plate matching, home interviews, postcard/tag surveys, GPS and mobile data.

Key points:
- Used for planning, model calibration and corridor studies.
- Number plate matching avoids stopping traffic but needs robust re-identification.
- Privacy concerns apply to GPS/mobile data.

## Parking studies

Key metrics: accumulation, turnover, duration, occupancy.

\[
\text{Parking load} = \text{accumulation} \times \text{average duration}, \qquad
\text{Turnover} = \frac{\text{number of vehicles using a bay}}{\text{time period}}
\]

Key points:
- Surveys record parked vehicles at intervals (accumulation curve).
- In-and-out surveys track duration and turnover.
- Findings guide parking pricing, supply and location.
- Cruising for parking adds congestion.

Tiny example: 200 parked cars × 1.5 h average duration = 300 vehicle-hours of parking demand over the survey period.

## Accident studies

Data: location, time, severity, road and weather conditions, cause factors.
Analysis: accident rate per vehicle-km, blackspot identification (locations with abnormally high frequency), collision diagrams, condition diagrams.

\[
\text{Accident rate} = \frac{\text{accidents} \times 10^6}{\text{vehicle-km}} \quad \text{or} \quad \frac{\text{accidents} \times 10^8}{\text{vehicle-km}}
\]

Key points:
- Use collision diagrams to see patterns (types, directions, times).
- Under-reporting and inconsistent records bias analysis.
- Countermeasures target causes: geometry, signage, speed, enforcement.

**Exam tip:** A numerical comparing accident rates of three sections per million vehicle-km is a classic exam problem – compute per unit exposure, not raw counts.

## Quick self-check
1. Compute PHF for hourly volume 2,000 with peak 15-min volume 550. — 2000/(4×550) ≈ 0.91.
2. Which speed is more appropriate for flow analysis: time-mean or space-mean? — Space-mean (harmonic mean).
3. Name two methods for O–D data collection. — Roadside interviews, number plate matching.

