# Introduction To Power Engineering (EET283) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Once generated, electrical energy must be moved from power stations to consumers with acceptable voltage and loss. This module covers transmission lines, transformers, distribution networks, and the substations and grid operation that tie them together.

## Transmission lines
Overhead lines carry power at high voltage to reduce current and I²R loss.
- Line parameters are resistance R, inductance L and capacitance C, distributed along the line.
- Short lines (< 80 km): Vs = Vr + I·Z, with Z = R + jX.
- Medium lines: nominal π or T models with half the capacitance at each end.
- Long lines: distributed-parameter (hyperbolic) solution; the Ferranti effect raises receiving-end voltage on light load.
- Voltage regulation = (|Vs| − |Vr|)/|Vr| × 100%.

**Exam tip:** Explain first why high voltage is used: P = VI cos φ, so for the same power a higher V means smaller I and losses proportional to I².

## Power transformers
A transformer transfers AC power between two magnetically coupled windings.
- Ideal relations: V1/V2 = N1/N2 = I2/I1.
- Step-up at generating stations, step-down at substations.
- A real transformer has copper and core losses; efficiency is often above 95%, and tap changers adjust voltage.
- Three-phase connections (star-star, delta-star and others) affect voltage levels and harmonic pathways.

## Distribution systems
Distribution takes power from substations to individual consumers.
- Primary distribution: 11 kV or 33 kV feeders.
- Secondary distribution: 400 V three-phase / 230 V single-phase.
- Topologies: radial (simple, cheapest), ring (more reliable) and interconnected.
- Feeders, distributors and service mains are distinguished by their role and by whether load is tapped along the way.

## Substations and grid operation
- A substation contains transformers, busbars, switchgear, protective relays and metering.
- Grid operation continuously balances generation and demand, keeping frequency and voltage within limits through load dispatch and control.
- Interconnected grids share reserves but can propagate disturbances; HVDC links connect asynchronous areas.
- A tiny example: transmitting the same power at 132 kV instead of 11 kV reduces current 12 times and line loss about 144 times.

## Quick self-check
1. Why transmit at high voltage? - To reduce current and hence I²R losses for a given power.
2. Ideal transformer current relation? - I1/I2 = N2/N1.
3. What is voltage regulation? - The rise or fall of receiving voltage from no load to full load, expressed as a percentage.
