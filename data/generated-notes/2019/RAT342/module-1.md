# Mechanical Measurements And Metrology (RAT342) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 1 lays the foundation for the whole subject: the elements of a measurement system, the definitions of accuracy and precision, the errors that limit an instrument, and the characteristics that describe its behaviour. These ideas are applied to force, displacement and surface measurements in later modules.

## Measurement system basics

A measurement system has three parts: a sensor (detects the quantity), a signal-conditioning stage (amplifies, filters, converts) and a display or recorder. The input is the measurand; the output should be a faithful scaled copy.

**Past KTU question:** Explain the concept of threshold in measurement systems.

Threshold is the smallest input change that produces a detectable output change. It is set by friction, hysteresis, sensor resolution and noise. A dead band is a range of inputs over which the output does not change; threshold is the width of that band at zero input. A smaller threshold means better sensitivity to tiny changes.

## Loading effect

**Past KTU question:** Define loading effect in a measurement system.

Loading effect is the change in the measured quantity caused by the instrument extracting energy from the system. A voltmeter draws current through its finite input impedance, dropping the voltage it is trying to measure. To keep the error small, a voltmeter needs high input impedance, an ammeter low resistance, and the instrument's impedance must be chosen relative to the source. Loading error is a systematic error, not a random one.

## Accuracy and precision

**Past KTU question:** Describe the differences between accuracy and precision with suitable examples.

- Accuracy: closeness of the measured value to the true value. It is affected by systematic errors (bias).
- Precision: closeness of repeated readings to each other. It is affected by random errors and describes repeatability, not correctness.

Example: four darts near each other but far from the bull's-eye are precise but not accurate; darts scattered around the bull's-eye are accurate on average but not precise. A good instrument needs both, plus resolution.

Related terms: trueness (systematic), repeatability (same conditions), reproducibility (different conditions), uncertainty.

## Hysteresis and drift

**Past KTU question:** Describe the concept of hysteresis and drift in measuring instruments.

- Hysteresis: the output for a given input depends on whether the input is increasing or decreasing. It comes from magnetic, elastic or friction effects; the maximum difference is the hysteresis error.
- Drift: a slow change of output with time, for a fixed input. Zero drift shifts the intercept; sensitivity drift changes the slope. Causes include temperature, ageing, supply variation and wear.

Calibration against a standard can correct bias and sensitivity drift, but random hysteresis is only reduced by better design.

## Errors in measurement

Errors are classified as systematic (calibration, loading, environmental), random (noise, vibration, human estimation) and gross (mistakes). Their combined effect is often expressed as uncertainty. Statistical treatment uses the mean and standard deviation of repeated readings; the standard uncertainty of the mean is s/√n.

**Exam tip:** For a "classify errors" question, give one concrete example of each class and one way to reduce it.

## Static characteristics

Range, span, sensitivity (output change per input change), linearity, resolution, threshold, hysteresis, accuracy, precision and uncertainty describe an instrument's static behaviour. Dynamic behaviour is described by response time, rise time and bandwidth, modelled as a first-order or second-order system.

## Quick self-check

1. Difference between accuracy and precision? Answer: accuracy is closeness to the true value; precision is closeness of repeated readings.
2. What causes loading error? Answer: the instrument draws energy from the measured system because of finite impedance.
3. Define threshold. Answer: the smallest input change that produces a detectable output change.
