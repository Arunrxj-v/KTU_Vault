# Biomedical Instrumentation (IC407) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module surveys biomedical imaging and related techniques: X-rays and their uses, fluoroscopy, angiography, endoscopy and diathermy, then CT, MRI, nuclear medicine (PET/SPECT), radiation therapy and ultrasound. Each section covers the principle, the information produced and the clinical application.

## X-rays - generation and uses
X-rays are high-energy electromagnetic radiation (~0.01-10 nm) produced when fast electrons strike a target.

- In an **X-ray tube**, a heated filament (cathode) emits electrons, a high voltage (30-150 kV) accelerates them, and they strike a tungsten anode; ~1% becomes X-rays, the rest heat.
- The spectrum has **bremsstrahlung** (continuous) plus **characteristic** lines from inner-shell transitions.
- Tissue attenuation depends on density and atomic number, giving bone/soft-tissue/air contrast.
- Uses: fracture and chest imaging, dental radiography, angiography guidance and radiotherapy.

**Exam tip:** Know the tube parts (filament, anode target, collimator, filters) and why the anode rotates - to spread heat over a larger area with a small focal spot.

## Diagnostic still picture, fluoroscopy, angiography, endoscopy, diathermy
- **Radiography (still picture):** one X-ray exposure on film or digital detector; high resolution, low dose per image.
- **Fluoroscopy:** real-time X-ray imaging with an image intensifier or flat-panel detector; higher dose because it is continuous.
- **Angiography:** vessel imaging after radiopaque contrast injection; digital subtraction removes background.
- **Endoscopy:** direct visual inspection via a flexible fibre-optic or CCD-tipped tube with a light source (GI tract, bronchoscopy, laparoscopy).
- **Diathermy:** high-frequency electrical or electromagnetic energy to cut/coagulate tissue surgically or heat it therapeutically; the frequency avoids neuromuscular stimulation.

## Computed tomography (CT)
CT reconstructs cross-sectional images from many X-ray projections around the body.

- A rotating tube and detector array measure attenuation along many lines; µ(x,y) is reconstructed from projections p(θ,t) = ∫ µ(x,y) ds.
- Reconstruction typically uses **filtered back-projection** or iterative methods.
- Hounsfield units: **HU = 1000 (µ - µ_water)/µ_water** (water 0, air -1000, bone ~+1000).
- Good bone and soft-tissue contrast without superposition; drawbacks are radiation dose and cost.

**Exam tip:** Contrast CT (tomographic reconstruction of attenuation) with plain radiography (a projection image with superimposed structures).

## Magnetic resonance imaging (MRI)
MRI uses nuclear magnetic resonance of hydrogen nuclei in a strong magnetic field.

- Protons precess at the Larmor frequency **ω = γB₀** (γ ≈ 42.6 MHz/T for ¹H).
- Gradients spatially encode the signal; RF pulses excite the spins, and T1/T2 relaxation gives tissue contrast.
- Non-ionising with excellent soft-tissue contrast, but it needs a superconducting magnet, shielding and care with metal implants; uses include brain, spine, joints and tumours.

## Nuclear medicine imaging (PET, SPECT)
- Radionuclides such as Tc-99m (SPECT) or F-18 FDG (PET) accumulate in target tissue and emit gamma rays.
- **SPECT** detects single gamma photons with a rotating Anger camera; **PET** detects coincident 511 keV annihilation photon pairs, giving better sensitivity and quantitative metabolic information.
- Images show function, not structure, and are often fused with CT or MRI.
- Drawbacks: low spatial resolution and tracer radiation dose.

**Exam tip:** PET vs SPECT: PET uses positron emitters and coincidence detection (better resolution); SPECT uses single-photon emitters and a collimator.

## Radiation therapy
Radiation therapy treats cancer by delivering ionising radiation to a target volume while sparing healthy tissue.

- Sources: external-beam radiation (linear accelerator), brachytherapy (source in or near the tumour), and targeted radionuclide therapy.
- The therapeutic ratio is maximised by fractionation and conformal/IMRT planning based on CT; absorbed dose is in gray (Gy, 1 J/kg).
- Side effects arise in rapidly dividing normal tissues.

## Ultrasound imaging
Ultrasound uses high-frequency sound (typically 2-15 MHz) and echoes.

- A piezoelectric transducer transmits pulses and receives echoes; reflector depth comes from round-trip time: **d = c·t/2** (c ≈ 1540 m/s in soft tissue).
- Echo amplitude reflects acoustic impedance mismatch: B-mode gives a 2-D image, M-mode a moving trace, Doppler mode blood velocity from frequency shift.
- It is non-ionising, real-time and cheap, but penetration is poor through bone or air and results are operator-dependent.
- Uses: obstetric imaging, echocardiography, abdominal and vascular studies.

## Quick self-check
1. **Why is the X-ray anode rotated?** To spread electron-beam heat over a larger area, allowing a small focal spot.
2. **What is the ¹H Larmor frequency at 1.5 T?** About 63.9 MHz (ω = γB₀, γ ≈ 42.6 MHz/T).
3. **How do PET and SPECT differ?** PET detects coincident annihilation photons; SPECT detects single gamma photons through a collimator.
