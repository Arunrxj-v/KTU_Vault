# Metrology and Instrumentation (ME312) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module deals with screw thread measurement, the analysis and measurement of surface texture, interference methods for roughness, and the autocollimator.

## Screw thread measurement
Screw thread terminology: **major diameter** (crest), **minor diameter** (root), **pitch** (axial distance between corresponding points), **pitch diameter** (effective diameter where the thread width equals the groove width), **flank angle**, **lead**, and **crest/root radius**.
- **Major diameter:** measured by a vernier or screw thread micrometer with V-anvils.
- **Minor/root diameter:** measured with a sharp V-anvil micrometer or by a thread comparator.
- **Pitch:** measured by a pitch gauge or a toolmaker's microscope.
- **Effective diameter by two-wire method:** two wires of known diameter d are placed in opposite thread grooves and the over-wire dimension M is measured:

  E = M - d [1 + cosec(alpha/2)] + (p/2) cot(alpha/2)

  where p is pitch and alpha is the thread angle (60 degrees for metric).
- **Three-wire method:** three wires are used (one on one side, two on the other) to ensure the measurement is taken across the threads; more accurate than the two-wire method because it avoids thread angle errors.
- **Flank angle and form:** checked by a profile projector or a toolmaker's microscope, comparing the magnified profile with a reference template.
**Exam tip:** For metric threads (alpha = 60), the best wire diameter is about 0.577p.

## Measurement of surface texture
Surface texture consists of **roughness** (short-wavelength deviations) superimposed on **waviness** (long-wavelength deviations) and lay (direction pattern). Surface traces are analysed for peak-to-valley height (Rt), RMS value and centre line average (CLA).

- **Ra (CLA):** arithmetic mean deviation from the mean line: Ra = (1/L) integral |y| dx.
- **Rz:** average of peak-to-valley heights of five sampling lengths.
- **Rt:** maximum peak-to-valley over the evaluation length.
- **RMS:** sqrt((1/L) integral y^2 dx), always slightly greater than Ra (for a sine wave RMS = 1.11 Ra).

## Methods of measuring surface roughness
**Stylus probe:** a diamond stylus tracks the surface and its vertical motion is converted to an electrical signal. **Tomlinson surface meter:** a stylus traces the surface and its motion is magnified mechanically/optically onto a smoked glass plate. **Talysurf:** a stylus instrument with amplifier and recorder, giving Ra, Rz and profile graphs.
Terms: **assessment length** (total length evaluated), **cut-off** (roughness width cut-off filters waviness), **sampling length** (length over which one value is assessed), and **evaluation length** (total traversed length, usually five sampling lengths).

## Interference method
Using an optical flat and monochromatic light, the fringe pattern reveals surface roughness: each fringe shift corresponds to lambda/2 of height change, so fringe curvature gives a direct measure of surface irregularity. Interferometers give better accuracy than stylus methods on very smooth surfaces.

## Autocollimator
An autocollimator projects a collimated beam onto a mirror and images the reflected beam. If the mirror tilts by theta, the reflected beam deviates by 2 theta, which is magnified and read on an eyepiece scale. It measures small angular deviations (seconds of arc), used for straightness, flatness, parallelism and alignment of machine tool beds and optical components.

## Quick self-check
1. Which is more accurate - two-wire or three-wire method?
   - Three-wire, because it avoids errors due to thread angle.
2. Define Ra.
   - Arithmetic mean of the absolute deviation of the profile from its mean line.
3. Why is lambda/2 significant in interference measurement?
   - One fringe shift corresponds to a surface height change of lambda/2.
