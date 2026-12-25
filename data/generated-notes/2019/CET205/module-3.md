# Surveying & Geomatics (CET205) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats error theory and least squares, then moves to modern instruments: total station, GPS/GNSS, and recent trends such as smart stations and LiDAR.

## Theory of errors
- Types: systematic (constant bias), random (accidental) and gross mistakes.
- True error = true value - observed value; residual = most probable value - observation.
- Random errors follow approximately a normal distribution; the standard deviation measures precision.
- Precision describes clustering, accuracy describes closeness to the truth.
- **Weight** of an observation is inversely proportional to its variance: w proportional to 1/sigma^2.

## Theory of least squares
- The most probable value is the one that minimises the sum of squares of residuals.
- For direct observations of equal weight: MPV = arithmetic mean.
- Weighted mean: x = sum(w x) / sum(w).
- For observations of different weights, the weighted residuals satisfy sum(w v) = 0.

## Method of normal equations
For indirect observations expressed as functions of unknowns:
1. Write observation equations of the form l + v = A x.
2. Form the normal equations A^T A x = A^T l.
3. Solve for the unknowns.
4. Compute residuals and check sum(w v) = 0.

Tiny example: three observations of an angle with different weights reduce to a weighted mean.

## Total station and EDM
- A total station integrates an electronic theodolite, an EDM and data processing.
- EDM principle: modulated light or infrared is sent to a prism; the phase difference gives the distance, D = (lambda/2)(N + dphi/2pi), with atmospheric corrections.
- Functions: horizontal and vertical angles, slope distance, coordinates, stakeout and data storage.
- Advantages: fast, precise, digital and one-person operation. Limitations: need for calibration, prism setup and battery care.

## GPS and GPS surveying methods
- GPS has three segments: space (satellites), control (ground stations) and user (receivers).
- Principle: satellite ranging gives distances to at least four satellites, and position is found by trilateration.
- Signal structure: L1 and L2 carriers, C/A and P codes, and the navigation message.
- Errors: ionosphere, troposphere, multipath, clock errors and satellite geometry (DOP); differential corrections improve accuracy.
- Methods: static (long sessions, mm-cm), rapid static, kinematic and DGPS (base-station corrections).
- Applications: control surveys, GIS, machine guidance and navigation.

## Recent trends
- **GNSS**: multi-constellation use of GPS, GLONASS, Galileo, BeiDou and NavIC.
- **Smart station**: total station combined with GNSS and imaging.
- **LiDAR**: laser pulses measure ranges; airborne or terrestrial; high-resolution terrain and structure models.

## Quick self-check
1. What is the weight of an observation proportional to? Answer: the inverse of its variance.
2. How many satellites are needed for a GPS fix? Answer: at least four.
3. What does DGPS add? Answer: differential corrections from a known base station.
