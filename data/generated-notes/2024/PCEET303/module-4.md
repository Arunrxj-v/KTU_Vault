# DC Machines & Transformers (PCEET303) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module extends transformer study to autotransformers and three-phase units: connections, vector groups, Scott connection, parallel operation, all-day efficiency and tap changers.

## Autotransformer
An autotransformer uses a single winding with a tapped portion shared by primary and secondary, so part of the power is transferred conductively and part magnetically. For the same core and winding utilisation its rating is higher than an equivalent two-winding transformer by a factor 1/(1 − K), where K is the voltage ratio; equivalently, the copper saved at the same rating is (1 − K) of the two-winding copper. It has better efficiency and regulation for a small voltage-ratio change, but the low-voltage side is not electrically isolated from the supply.

**Exam tip:** Derive the rating advantage from the fact that the common winding carries only the difference current.

## Three-phase transformer connections
Three-phase transformation uses three single-phase units or one three-limb core. Connections include Y-Y, Δ-Δ, Y-Δ and Δ-Y. Y-Y gives a neutral but suffers triple-harmonic magnetising current and unbalanced neutral voltages; Δ-Δ is reliable and permits one unit to be removed (open delta) at reduced capacity; Y-Δ is common for step-down distribution because the delta suppresses harmonics; Δ-Y is used for step-up. Line-to-phase voltage ratios differ: √3 for Y and 1 for Δ, so the overall line-voltage ratio depends on both connections.

**Exam tip:** Compute the line-to-line ratio by combining the turns ratio with the √3 factors of each side.

## Power versus distribution transformers
A power transformer handles bulk power at high voltage and operates near full load; it is designed for high efficiency at rated load and weighs less per kVA. A distribution transformer serves many small loads and spends much time lightly loaded; its all-day efficiency (energy efficiency over 24 h) matters more than full-load efficiency, so core loss is minimised.

**Exam tip:** All-day efficiency = output energy/input energy over 24 h; use the load cycle to compute it.

## Scott connection and vector groups
The Scott connection converts three-phase to two-phase using two single-phase transformers: the main transformer is connected across two lines with the teaser centre-tapped, and the teaser transformer connects the third line to the centre tap, with teaser turns = (√3/2) × main turns. This gives two phases 90° apart.

Vector groups use the clock convention: the HV phasor points at 12 and the LV phasor's hour indicates the displacement, for example Yy0 (0°), Dd0, Yd1 (30°), Yd11 (−30°), Dy1 and Dy11. They matter for parallel operation.

**Exam tip:** 30° steps come from Y/Δ combinations; 0° and 180° come from like combinations.

## Parallel operation and tap changers
Parallel transformers need the same voltage ratio (turns ratio), the same polarity, phase sequence and phase displacement (vector group), and similar percentage impedance; desirable conditions include similar kVA, losses and magnetising current. Mismatch causes circulating currents.

Off-circuit tap changers change taps only when de-energised; on-load tap changers (OLTC) use a diverter switch with transition resistors to change tap without interrupting the load, usually on the HV side where current is lower.

**Exam tip:** List essential conditions first, then desirable ones; questions often award marks for the distinction.

## Quick self-check
1. What is the rating advantage of an autotransformer? 1/(1 − K) over the equivalent two-winding transformer.
2. Which vector group indicates a 30° lag? Yd11 (LV at 11 o'clock, −30°).
3. What are essential conditions for paralleling transformers? Equal voltage ratio, same polarity and phase sequence, same vector group, similar impedance.
