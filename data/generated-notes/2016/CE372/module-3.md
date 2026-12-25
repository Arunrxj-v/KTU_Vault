# Engineering Hydrology (CE372) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Runoff is the water that leaves a catchment through its streams. This module covers the components and measurement of streamflow, the shape of the flood hydrograph, and unit-hydrograph theory, which is the standard tool for predicting a flood hydrograph from rainfall.

## Runoff and its components
**Definition:** the portion of precipitation that appears as flow in streams, after abstractions.

Key points:
- Components: surface runoff, interflow (subsurface storm flow) and base flow (groundwater).
- Affected by rainfall characteristics (amount, intensity, duration, distribution) and catchment characteristics (area, shape, slope, soil, land use, drainage density).
- Direct runoff = surface runoff + interflow; base flow sustains streams in dry weather.

**Exam tip:** separate direct runoff from base flow before doing any hydrograph analysis.

## Streamflow measurement
- **Stage-discharge (rating) curve:** Q = f(H), established by simultaneous stage and velocity-area measurements.
- **Area-velocity method:** Q = Σ(a × v), with current meters or floats.
- **Weirs and flumes** for small streams.
- **Dilution gauging** using a tracer, Q = injected mass / concentration.
- **Ultrasonic and electromagnetic flow meters** for modern gauging.

Key point: extrapolating the rating curve beyond the highest gauged stage is uncertain, so flood discharge is often estimated by slope-area methods.

## Hydrograph analysis
A hydrograph is a plot of discharge against time, with a rising limb, crest and recession limb.

- **Time of concentration (tc):** time from the end of rainfall excess to the end of runoff.
- **Base-flow separation:** straight-line, fixed-base or variable-slope methods.
- **Direct runoff hydrograph (DRH):** obtained after separating base flow.
- **Effective rainfall:** the rainfall excess derived from the φ-index.

Key points:
- The recession limb generally follows an exponential decay, Qt = Q0 K^(t-r).
- Hydrograph shape reflects catchment shape, slope and drainage network.

## Unit hydrograph (UH)
**Definition:** the DRH resulting from 1 cm (or 1 mm) of effective rainfall uniformly over the catchment in a unit duration.

Assumptions:
- Effective rainfall is uniformly distributed over the catchment.
- It is uniform in time within the unit duration.
- Base flow is removed, and the catchment response is linear and time-invariant.

Procedures:
- Derive the UH by dividing the DRH ordinates by the effective rainfall depth.
- Change duration using the **S-curve** (for a shorter duration) or by superposing lagged hydrographs (for a longer one).
- Synthetic unit hydrographs: Snyder's method (U = Ct^(0.3) parameters) and the SCS dimensionless UH.

**Exam tip:** convolution of the effective rainfall hyetograph with the UH gives the flood hydrograph; show the tabular calculation.

## Instantaneous unit hydrograph
As the storm duration approaches zero, the UH becomes the instantaneous unit hydrograph (IUH), which characterises the catchment alone. For a linear reservoir the IUH is:
**u(t) = (1/K) e^(-t/K)**
with K the storage constant. Conceptual models (Nash cascade of linear reservoirs) use this form.

## Quick self-check
1. State the assumptions of the unit hydrograph.
   - Uniform areal and temporal distribution of effective rainfall, linear time-invariant response, and a fixed base-flow treatment.
2. What is the difference between DRH and UH?
   - The DRH is for one actual storm; the UH is the DRH for one unit (1 cm) of effective rainfall.
3. How is a 2-h UH converted into a 1-h UH?
   - Using the S-curve method, then dividing ordinates by the reduction factor and shifting by the new duration.
