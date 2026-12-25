# Surveying (CE207) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers curves and earthwork diagrams, electromagnetic distance measurement, total stations, and the theory of errors that governs the adjustment of survey observations.

## Curves
Curves join straight lines smoothly in roads and railways.
- Simple circular curve: radius R, deflection angle Δ; tangent length T = R tan(Δ/2), curve length L = πRΔ/180, external distance E = R [sec(Δ/2) - 1].
- Setting out: by offsets from the tangent or chord, or by deflection angles.
- Vertical curves smooth changes of gradient.

## Mass diagram
A **mass diagram** plots cumulative earthwork volume against chainage for cut and fill.
- Construction: compute cross-sectional areas along the alignment, compute volumes between sections (trapezoidal or prismoidal), accumulate them and plot the algebraic sum.
- Rising ordinates mean excess cut, falling ordinates mean fill; a maximum ordinate marks the end of a cut-to-fill balance.
- Uses: balancing cut and fill, finding the average haul distance, identifying free haul and overhaul, and planning borrow pits and spoil areas.

**Past KTU question:** Construction methods and uses of the mass diagram.

## Electromagnetic distance measurement (EDM)
EDM measures distance indirectly from the travel time or phase of an electromagnetic wave.
- Principle: distance D = (1/2)(nλ + Δφ·λ/2π) using the phase difference between transmitted and received modulation; v = fλ.
- Instruments use amplitude modulation (AM), frequency modulation (FM) or phase comparison of infrared, microwave or visible-light carriers.
- Types: short-range (infrared, hand-held), medium-range and long-range (microwave).
- **Distomat** is a family of electro-optical distance-measuring instruments (Wild) that measure phase shift in infrared or light; mounted on a theodolite they give precise distances.
- Advantages: fast, accurate over long distances, and usable where taping is difficult; limitations: corrections for reflector constants and for atmospheric temperature and pressure.

**Past KTU question:** Types of EDM and modulation; EDM principle; Distomat types.

## Total station
A total station integrates an electronic theodolite, an EDM unit, a microprocessor and data storage.
- **Advantages**: simultaneous measurement of horizontal angle, vertical angle and slope distance; automatic computation of coordinates; on-board memory; stake-out functions.
- **Applications**: setting out, topographic survey, monitoring, as-built survey, road and mining work.
- **Field procedure**: set up over a station, level, enter station coordinates and orientation (backsight), measure the backsight, then observe targets; record and transfer data.
- **Errors**: instrument errors (collimation, index, vertical axis), target/prism errors (height, mis-centring), environmental errors (temperature, pressure, refraction) and operator errors.
- Total stations can be connected to GPS receivers and laser scanners.

**Past KTU question:** Advantages and applications of total station; types of errors; field procedure.

## Theory of errors
- **True error** = observed value - true value. Sources: instrumental, personal and natural.
- **Types**: mistakes (gross), systematic (cumulative) and random (compensating).
- Random errors follow approximately the normal distribution: small errors are common, large errors rare, and positive and negative errors are equally likely.
- **Most probable value (MPV)**: the value most likely to be true - for direct observations of equal weight, the arithmetic mean. For unequal weights, the weighted mean: x̄ = Σwx/Σw.
- **Weight**: a number proportional to the reliability of an observation; w ∝ 1/σ².
- **Laws of weights**: for independent quantities, 1/w(A ± B) = 1/wA + 1/wB. Example: A weight 1, B weight 2 -> weight of A+B and of A-B = 2/3.
- **Principle of least squares**: the MPV set of values minimises the sum of the weighted squares of residuals. This gives the **normal equations**.
- Example: A = 40° (w1), B = 60° (w1), A+B = 101° (w1). Residuals v1 = A - 40, v2 = B - 60, v3 = A + B - 101. Minimising Σv² gives 2A + B = 141 and A + 2B = 161, so A = 40.33° and B = 60.33°.

**Past KTU questions:** Most probable value, least-squares principle, laws of weights, normal equation.

## Quick self-check
1. **What is the weight of A+B if A (w = 1) and B (w = 3) are independent?** 1/w = 1 + 1/3 = 4/3, so w = 3/4.
2. **What does a maximum on a mass diagram indicate?** The end of a cut-to-fill balance section.
3. **State two advantages of a total station.** Combined angle and distance measurement, and automatic coordinate computation with data storage.
