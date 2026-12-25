# Metrology and Instrumentation (ME312) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers machine tool metrology, laser interferometers, coordinate measuring machines and machine vision systems.

## Machine tool metrology
Machine tool metrology checks that a machine is geometrically accurate and rigid, because errors are copied to the workpiece.
**Alignment testing** of machine tools includes:
- **Lathe:** level of the bed in longitudinal and transverse directions, straightness of the bed ways, parallelism of the spindle axis to the bed (spindle axis should be parallel in both planes), tailstock alignment, and true running of the spindle nose.
- **Milling machine:** flatness and level of the table, parallelism of the table surface to the spindle axis, perpendicularity of spindle axis to the table, and squareness of table movement.
- **Drilling machine:** verticality of the spindle to the table, radial run-out of the spindle, and true running of the chuck.

Testing uses dial indicators, test mandrels, spirit levels and squares. Errors arise from wear, distortion, thermal effects and assembly inaccuracies.

## Advanced measuring devices - laser interferometers
A laser interferometer measures distance by counting interference fringes of a helium-neon or stabilised laser. A beam splitter sends light to a fixed reference and to a moving reflector; the recombined beams produce fringes, each corresponding to a displacement of lambda/2. Counts are converted to displacement with fringe interpolation giving nanometre resolution.
Applications: calibration of CNC axes, straightness, squareness, angular errors, pitch and yaw, and measurement of machine tool errors. Advantages: high accuracy, long range, non-contact and traceable. Limitations: sensitivity to temperature, humidity and air refractive index, and the need for a stable optical path.

## Coordinate Measuring Machine (CMM)
A CMM measures three-dimensional coordinates of points on a workpiece; software fits features (planes, circles, cylinders) and computes dimensions, form and position errors.
**Components and construction:** a granite table, a movable bridge/gantry carrying a vertical ram, the probe head, scales/encoders on each axis, and control/software. Materials include granite (stable, insulating) and aluminium or cast iron.
**Types:** bridge (most common), cantilever, horizontal arm, gantry (very large parts), and articulated-arm portable CMMs.
**Advantages and applications:** high accuracy, fast inspection of complex parts, flexible for many geometries, computerised records and statistical analysis. Applications include automotive, aerospace, dies and moulds, and inspection of first articles.
**Probes:** contact probes - hard probes and touch-trigger probes (kinematic switching) and scanning probes (continuous measurement); non-contact probes - laser triangulation, optical and vision probes for soft or delicate surfaces.

## Machine vision
Machine vision uses cameras and computers to inspect or guide manufacturing.
**Functions:** image acquisition, preprocessing, segmentation, feature extraction, measurement and decision-making.
**Steps in machine vision:** (1) illumination and imaging of the object, (2) image capture by camera, (3) image preprocessing (filtering, edge detection), (4) feature extraction/segmentation, (5) measurement or classification, (6) decision and output (accept/reject, robot guidance).
**Applications and advantages:** dimensional inspection, presence/absence checks, surface defect detection, OCR, robot guidance and assembly verification. Advantages: fast, non-contact, consistent, repetitive and suitable for 100% inspection; limitations include sensitivity to lighting, cost, and difficulty with complex or shiny surfaces.
**Exam tip:** Distinguish contact vs non-contact probes and list the steps of machine vision - both are common short questions.

## Quick self-check
1. What does a laser interferometer measure and how?
   - Displacement by counting interference fringes; each fringe is lambda/2 of movement.
2. Name two CMM configurations.
   - Bridge and cantilever (also horizontal arm, gantry).
3. List two advantages of machine vision.
   - Fast non-contact inspection and consistent repeatable results.
