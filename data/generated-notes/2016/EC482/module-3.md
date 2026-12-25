# Biomedical Engineering (EC482) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module explains the four major imaging modalities: X-ray, computed tomography, ultrasound and magnetic resonance imaging. For each it covers the physical principle, system components, applications and trade-offs. The common goal is non-invasive imaging of internal structure.

## X-ray imaging
Definition: Projectional imaging using the differential attenuation of X-rays by tissue.
- X-rays are produced by accelerating electrons into a tungsten anode, giving Bremsstrahlung plus characteristic lines.
- Attenuation I = I0 e^(-mu x); bone (high density and Z) attenuates more than soft tissue, giving contrast.
- Components: X-ray tube, collimator, patient, anti-scatter grid, detector or film, and a generator with kVp/mAs control.
- Applications: radiography, fluoroscopy, mammography, angiography and radiotherapy planning.
- Limitations: 2D projection with superposition and ionising radiation dose.
**Past KTU question:** Explain the working of an X-ray machine with illustration; list the applications of X-ray imaging.

## Computed tomography
Definition: 3D reconstruction of X-ray attenuation from many projections.
- A rotating X-ray source and detector array acquire projections at many angles.
- Attenuation coefficients are reconstructed by filtered back-projection or iterative methods; Hounsfield units: water = 0, air = -1000, bone about +1000.
- Components: gantry, high-voltage generator, detector array, slip rings, reconstruction computer and patient table.
- Advantages: cross-sectional slices without superposition and high contrast resolution. Drawbacks: radiation dose, cost and motion sensitivity.
**Past KTU question:** Describe the principle of the Computed Tomography (CT) scan system with a neat block diagram.

## Ultrasonic imaging
Definition: Imaging with high-frequency sound (1-15 MHz) reflected from tissue interfaces.
- A piezoelectric transducer transmits pulses and receives echoes; depth comes from d = c t/2, with c about 1540 m/s in tissue.
- Acoustic impedance mismatch causes reflection; coupling gel removes the air gap.
- Modes: A, B, M and Doppler; real-time B-mode builds 2D images.
- Advantages: non-ionising, real-time and cheap. Limits: operator dependence, penetration-versus-resolution trade-off, obstruction by gas and bone.
- Applications: obstetrics, echocardiography, abdominal imaging and Doppler blood flow.
**Past KTU question:** Explain the principle of Ultrasonic Imaging with suitable diagrams; also list its applications.

## MRI
Definition: Imaging based on nuclear magnetic resonance of hydrogen nuclei in a strong magnetic field.
- Proton spins align with B0 (1.5-3 T superconducting magnet); RF pulses tilt the magnetisation.
- Relaxation times T1 and T2 plus proton density give tissue contrast; gradient coils encode position.
- Components: superconducting magnet with cryogen, shim coils, gradient coils, RF coils and a spectrometer/reconstruction computer.
- Advantages: no ionising radiation and excellent soft-tissue contrast. Drawbacks: cost, long scan time, contraindications such as implants, and claustrophobia.
**Past KTU question:** What is the principle behind MRI imaging? Explain the various components of the MRI system with necessary illustration.

## Quick self-check
1. What physical quantity does a CT image represent?
   Answer: The linear X-ray attenuation coefficient, displayed in Hounsfield units.
2. How is depth obtained in ultrasound?
   Answer: From the round-trip echo time, d = c t/2.
3. Which modality gives the best soft-tissue contrast without ionising radiation?
   Answer: MRI.
