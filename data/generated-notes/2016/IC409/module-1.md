# Analytical Instruments (IC409) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Analytical instruments measure the chemical or physical properties of a sample and convert them into a usable electrical signal. This module introduces the building blocks common to all instruments and the performance characteristics used to compare them.

## Block diagram of an analytical instrument
Most instruments share a common signal chain:

- A sample-handling section brings the analyte to the sensing region.
- A transducer converts the chemical or physical property into an electrical quantity.
- Signal conditioning (amplification, filtering, digitisation) prepares the signal for display or processing.
- A readout or recorder presents the result, and a controller sets operating parameters.

**Exam tip:** Draw the chain for a named instrument (e.g. spectrophotometer) - it is a common short-answer question.

## Performance characteristics
- Accuracy is closeness to the true value; precision is repeatability of measurements.
- Sensitivity is the change in output per unit change in input, i.e. the slope of the calibration curve.
- Selectivity describes response to the analyte in the presence of interferents.
- Limit of detection (LOD) is the smallest concentration distinguishable from blank noise, often 3σ of the blank.
- Dynamic range spans from LOD to the upper limit of linear response.
- Resolution is the smallest difference between two distinguishable values.

Example: if the blank standard deviation is 0.5 mV and the calibration slope is 10 mV/ppm, LOD ≈ 3 × 0.5 / 10 = 0.15 ppm.

**Exam tip:** Distinguish accuracy from precision with the classic target analogy: scattered hits are imprecise; off-centre but tight clusters are precise yet inaccurate.

## Errors and calibration
- Systematic errors (bias) shift all readings - caused by faulty calibration, drift or interference.
- Random errors scatter around the mean - reduced by averaging.
- Calibration uses standards of known concentration; a linear regression of response versus concentration gives slope and intercept.
- Regular zero and span checks keep an instrument in specification.

**Exam tip:** A calibration curve is only valid within the range of standards used - extrapolation is unreliable.

## Static and dynamic characteristics
Static characteristics include linearity, hysteresis, dead band, drift and threshold. Dynamic characteristics describe response to changing input: speed of response, time constant, rise time and bandwidth. A first-order instrument responds exponentially with time constant τ; a second-order instrument may oscillate if underdamped.

## Quick self-check
1. Difference between accuracy and precision? - Accuracy is closeness to truth; precision is repeatability.
2. Define LOD. - The minimum detectable concentration, typically 3σ above blank noise.
3. What is sensitivity? - Output change per unit input change (calibration slope).
