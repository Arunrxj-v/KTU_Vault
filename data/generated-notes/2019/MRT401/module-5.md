# Advanced Automation Systems (MRT401) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers reconfigurable and learning-oriented manufacturing concepts: the reconfigurable manufacturing system, learning curves, maintenance and diagnostics, and safety monitoring. Together they describe how a modern plant stays productive over its lifetime.

## Reconfigurable manufacturing system
A reconfigurable manufacturing system (RMS) is designed at the outset for rapid change in structure, hardware and software in response to market changes. It combines the high throughput of dedicated lines with the flexibility of an FMS.

Key characteristics:
- **Modularity** of machines and controls.
- **Integrability** of new modules.
- **Customized flexibility** - only the needed flexibility is built in.
- **Convertibility** for new product functions.
- **Scalability** to adjust capacity.
- **Diagnosability** for quick fault identification.

**Past KTU question:** Describe Reconfigurable manufacturing system.

**Exam tip:** contrast RMS with FMS: FMS is general-purpose flexibility, RMS is reconfigurable capacity focusing on a product family.

## Learning curves
A learning curve expresses the improvement of productivity (or decline of unit cost) as cumulative production doubles:

T(n) = T(1) * n^b, where b = log(learning rate) / log 2

For an 80% learning rate, the time for the 2n-th unit is 80% of the time for the n-th unit.

Key points:
- Steep curves indicate quick learning; a 100% rate means no learning.
- Causes: operator skill, process improvements, better tooling, work standardization.
- Used for cost estimation, capacity planning and pricing.

**Past KTU question:** Define Learning curves.

**Exam tip:** be able to compute the 4th-unit time from the first-unit time and the learning rate.

## Maintenance and diagnostics
Maintenance strategies:
- **Corrective (breakdown):** repair after failure.
- **Preventive:** scheduled servicing based on time or usage.
- **Predictive (condition-based):** act on measured condition (vibration, temperature, oil analysis, current signature).
- **Proactive:** eliminate root causes through design and reliability engineering.

**Past KTU question:** Explain the modes of operation typically used in modern maintenance and repair diagnostics subsystem.

Modes of operation of a diagnostic subsystem typically include continuous monitoring, periodic self-test, fault detection and isolation, alarm and event logging, and remote diagnostics. Total productive maintenance (TPM) adds operator involvement and overall equipment effectiveness (OEE) tracking.

Key points:
- Diagnostics shorten mean time to repair (MTTR); preventive maintenance lengthens mean time between failures (MTBF).
- OEE = availability x performance x quality.

## Safety monitoring
Safety monitoring protects people and equipment independently of the productive control.

Key elements:
- Risk assessment and category/performance-level determination (ISO 12100, ISO 13849, IEC 62061).
- Guarding, interlocked doors, light curtains, safety mats and scanners.
- Emergency stop circuits with the required stop category.
- Safety PLCs and safe torque off (STO) for drives.
- Monitoring of intrusion, temperature, pressure and other hazardous conditions.
- Warning signals (lamps, sirens) and safe zones for robots.

**Past KTU question:** Explain how safety monitoring is done in manufacturing systems.

Key points:
- Safety functions must fail safe and be validated separately from normal control.
- Redundancy and self-checking are used where high performance levels are required.
- Safety is not the same as security, but both must be coordinated.

**Exam tip:** show the layers: risk assessment -> safeguards -> safety control -> verification.

## Quick self-check
1. What distinguishes RMS from FMS? Answer: RMS focuses on reconfigurable, scalable capacity for a product family.
2. What does an 80% learning curve mean? Answer: unit time falls to 80% whenever cumulative output doubles.
3. Define OEE. Answer: availability x performance x quality.
