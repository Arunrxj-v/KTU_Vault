# Power Quality (EE465) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Harmonic indices condense harmonic spectra into numbers used for standards compliance and billing. This module defines the common indices, distinguishes displacement from total power factor, surveys IEEE/IEC standards, and covers power-quality monitoring instruments.

## Harmonic indices
Let I₁ be the fundamental RMS, Ih the RMS of harmonic h, and I_rms the total RMS.
- **Crest factor (CF):** peak value / RMS value.
- **Distortion factor (DF):** harmonic content relative to the fundamental, √(Σ_{h≥2} Ih²)/I₁.
- **THD (Total Harmonic Distortion):** **THD = √(Σ_{h≥2} Ih²)/I₁** - harmonics relative to the fundamental.
- **TDD (Total Demand Distortion):** √(Σ Ih²)/I_load - relative to maximum demand current; IEEE 519 uses it because it does not exaggerate distortion at light load.
- **TIF (Telephone Influence Factor):** weighted sum of harmonics using telephone weighting, estimating interference.
- **DIN sensitivity** and **C-message weights:** weighting curves approximating human ear sensitivity to audible noise.
- Also **K-factor** (transformer derating) and **harmonic factor** Ih/I₁.

## Displacement vs total power factor
- **Displacement power factor (DPF):** cos φ₁, the phase angle between fundamental voltage and current.
- **Total power factor (TPF):** P/S = DPF / √(1 + THD_I²) for low voltage distortion. Distortion lowers TPF even when DPF is unity.

**PF = P/S = DPF / √(1 + THD_I²).**

## Power quality standards
- **IEEE 519:** recommended practice for harmonic control - limits harmonic current injection at the PCC (depending on the Isc/IL ratio) and harmonic voltage distortion at the PCC.
- **IEEE 1433:** guide for power quality measurements (terminology and measurement practice).
- **IEC 61000:** the EMC family - 61000-3-2/3-12 harmonic current emission limits, 61000-4-x immunity tests, and 61000-2-x compatibility levels.

## Power quality monitoring
Objectives: diagnose disturbances, verify compliance, locate sources, plan upgrades and settle disputes.

Measurement issues: correct RMS window (10 cycles per IEC), transducer accuracy, sampling rate and anti-aliasing, harmonic analysis window (rectangular window with synchronised sampling), time synchronisation, and placement at the PCC.

Instruments:
- **Power quality analyzer:** captures waveforms, RMS trends, sags/swells, transients and harmonics.
- **Harmonic spectrum analyzer:** resolves individual harmonic magnitudes and phases.
- **Flicker meter:** measures flicker severity (Pst, Plt) per IEC 61000-4-15.

**Exam tip:** THD uses the fundamental denominator while TDD uses load current - a classic comparison question.

## Quick self-check
1. THD formula? - √(Σ_{h≥2} Ih²)/I₁.
2. Difference between DPF and TPF? - DPF considers only fundamental phase shift; TPF includes harmonic distortion (P/S).
3. Why does IEEE 519 prefer TDD? - It is referenced to maximum demand current, so it does not exaggerate distortion at light load.
