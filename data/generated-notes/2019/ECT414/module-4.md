# Biomedical Engineering (ECT414) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the imaging and analytical instruments used for diagnosis: ultrasound, computed tomography, nuclear magnetic resonance, X-ray, and laboratory instruments such as the flame photometer and pH meter.

## Ultrasound imaging
Ultrasound (1-15 MHz) is transmitted into tissue in short pulses; echoes returned from interfaces are detected and their delay gives depth (depth = c·t/2, with c ≈ 1540 m/s in soft tissue). Amplitude gives brightness. Modes:
- **A-mode:** amplitude vs depth (ophthalmic biometry).
- **B-mode:** 2-D brightness image from a scanned beam.
- **M-mode:** motion vs time (cardiac valves).
- **Doppler:** velocity from frequency shift.

Transducers are piezoelectric (PZT) and can be pulsed for both transmit and receive. Resolution improves with higher frequency, but penetration decreases.

**Past KTU question:** Explain the principle of ultrasound imaging with illustrations.

**Exam tip:** Quote the pulse-echo principle and axial resolution ≈ pulse duration × c/2.

## Computed tomography (CT)
CT reconstructs cross-sectional images from X-ray attenuation measured along many directions. The attenuation follows the Beer-Lambert law I = I0 exp(−∫μ dl); a detector ring measures projections, and image reconstruction (filtered back-projection or iterative methods) recovers the μ map. The Hounsfield number is HU = 1000(μ − μwater)/μwater.

Advantages over X-ray: true 3-D / cross-sectional views without overlap, better contrast resolution (soft tissue), quantitative density, and guided intervention. Disadvantages: higher dose, cost and motion sensitivity.

**Past KTU questions:** Explain the principle and image reconstruction in computed tomography. List any four applications of X-rays in the medical field. Explain the advantages of CT imaging over X-ray imaging.

**Exam tip:** X-ray applications: fracture detection, chest imaging, dental imaging, angiography, radiotherapy planning, mammography.

## Nuclear magnetic resonance (NMR/MRI)
Nuclei with odd spin (e.g. 1H) align in a strong magnetic field B0 and precess at the Larmor frequency f = γB0/(2π) (γ ≈ 42.58 MHz/T for protons). An RF pulse flips the magnetisation; relaxation times T1 and T2 and proton density give contrast. Gradient coils encode spatial position (slice selection, phase and frequency encoding), and the signal is reconstructed by 2-D Fourier transform.

**Past KTU question:** What is Nuclear Magnetic Resonance imaging? Explain the working principle with illustrations.

**Exam tip:** MRI gives excellent soft-tissue contrast with no ionising radiation, but is slow, expensive and contraindicated with ferromagnetic implants.

## X-ray imaging
X-rays are produced by accelerating electrons onto a metal target in a vacuum tube. Differential absorption (bone high, soft tissue low) creates a projection image on a detector or film. Fluoroscopy gives real-time images; angiography, CT and radiotherapy all build on X-rays.

## Analytical instruments
- **Flame photometer:** a sample is aspirated into a flame; atoms are excited and emit characteristic wavelengths, whose intensity is proportional to concentration (after calibration). It measures Na+, K+, Li+, Ca2+ in solution (e.g. serum electrolytes). Principle: emission photometry.
- **pH meter:** a glass electrode (hydrogen-ion-selective membrane) develops a potential E = E0 − (2.303RT/F)pH relative to a reference electrode (Ag/AgCl); the measured cell voltage is converted to pH. It must be calibrated with standard buffers (4, 7, 10).

**Past KTU questions:** What is the principle of working of a flame photometer? Explain the working of a pH meter.

**Exam tip:** The glass electrode is the key: its potential responds to H+ activity, not concentration directly.

## Quick self-check
1. What physical principle does ultrasound imaging use?
   A: Pulse-echo: the time delay of reflected ultrasound gives depth, and echo amplitude gives tissue brightness.
2. Why does MRI have better soft-tissue contrast than CT?
   A: Contrast depends on proton density, T1 and T2, which differ strongly between soft tissues, whereas CT mainly measures X-ray attenuation.
3. How does a flame photometer identify an element?
   A: By the characteristic emission wavelength of the excited atoms of that element in a flame.
