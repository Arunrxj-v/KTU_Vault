# SURVEYING & GEOMATICS (PBCET304) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
Module 3 moves from error theory to modern instruments: total stations, GPS and recent developments, including how least squares and weights combine redundant observations.
## Types of errors
- **Mistakes (blunders):** gross carelessness; detected by repetition and independent checks.
- **Systematic (cumulative) errors:** follow a physical law, e.g. a short tape or refraction; they accumulate and can be corrected.
- **Random (accidental) errors:** small, irregular and unavoidable; reduced statistically.
**Exam tip:** Systematic errors are corrected; random errors are averaged out.
## Theory of least squares and most probable value
The most probable value minimizes the sum of squares of residuals.
- For n equally weighted observations of one quantity, it is the arithmetic mean.
- Residuals v = observation − mean; Σv = 0 and Σv² is a minimum.
- σ = √(Σv²/(n−1)); standard error of the mean σm = σ/√n.
## Weighting of observations
A **weight** expresses relative reliability, inversely proportional to variance.
- Weighted mean: x̄ = Σ(wx)/Σw.
- Weights may follow repetition count or the inverse of the variance.
**Exam tip:** Weights 2, 3, 5 on x1, x2, x3 give (2x1 + 3x2 + 5x3)/10.
## Normal equations for indirectly observed quantities
Observations expressed as functions of unknowns are linearized as v = Ax − l.
- Least squares gives the normal equations AᵀAx = Aᵀl.
- Solve for corrections x, update unknowns, repeat if needed.
- With weights: AᵀWAx = AᵀWl.
**Exam tip:** Most marks lie in setting up the observation and normal equations correctly.
## Total station: concept of EDM
An **EDM** unit measures distance electronically.
- Phase method: D = (λ/2)(φ/2π) + n(λ/2).
- Pulse method: D = c·t/2.
A total station combines EDM with an electronic theodolite and an on-board computer.
## Total station: principles, working, advantages, applications
- **Working:** set up and level, orient by backsight, measure horizontal and vertical angles and slope distances; the processor reduces to coordinates and elevations.
- **Advantages:** one instrument for angles and distances, fast, accurate, digital storage, built-in COGO and traverse software.
- **Applications:** traversing, detail survey, setting out, road alignment, volumes, deformation monitoring.
**Exam tip:** Quote accuracy, speed, digital recording and software as advantages.
## GPS: components and principles
- **Space segment:** the satellite constellation in six orbital planes.
- **Control segment:** master control and monitor stations.
- **User segment:** receivers.
Position comes from intersecting ranges to four or more satellites at known positions.
## Satellite ranging and calculating position
- ρ = c·Δt.
- ρ = √[(Xs−Xr)² + (Ys−Yr)² + (Zs−Zr)²] + c·δt.
- Four unknowns (X, Y, Z, clock bias) need four satellites, solved by least squares.
- Carrier phase is far more precise than code pseudorange.
## GPS signal structure and applications
- **L1** (1575.42 MHz) carries the C/A code; **L2** (1227.60 MHz) carries the P code; the navigation message rides on the carriers.
- **Applications:** navigation, surveying and mapping, GIS capture, geodesy, agriculture, tracking and timing.
**Exam tip:** C/A is the civil code on L1; P is the precise code.
## GPS surveying methods: static, rapid static, kinematic, DGPS
- **Static:** long occupations; highest accuracy over long baselines.
- **Rapid static:** short occupations with fast ambiguity resolution on short baselines.
- **Kinematic:** base at a known point plus a moving rover; RTK sends corrections in real time.
- **DGPS:** a reference station broadcasts pseudorange corrections; metre-level accuracy.
## Recent trends: GNSS, Smart Station, LiDAR
- **GNSS:** the generic term for GPS, GLONASS, Galileo, BeiDou and augmentation systems; multi-constellation receivers improve availability and accuracy.
- **Smart Station:** a total station with an integrated GNSS receiver for free setup.
- **LiDAR:** laser ranging producing dense 3D point clouds from airborne, terrestrial or mobile platforms, used for terrain models, forestry, infrastructure and heritage.
## Quick self-check
1. Which error type can be removed by calibration? - Systematic error.
2. What is the minimum number of satellites for a fix? - Four (three coordinates plus clock bias).
3. What does a weight represent? - Relative reliability, inversely proportional to variance.
