# Biomedical Instrumentation (MRT322) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module surveys biomedical imaging techniques: X-ray generation and uses, fluoroscopy, angiography, endoscopy and diathermy, CT, MRI and nuclear medicine (PET, SPECT), radiation therapy and ultrasound imaging.

## X-rays: principles and uses
X-rays are electromagnetic radiation (wavelength ~0.01–10 nm) that penetrates matter and is attenuated by it.
- Generation: electrons accelerated by a high voltage strike a metal target in a vacuum tube, producing bremsstrahlung and characteristic radiation.
- Attenuation depends on tissue density and atomic number: bone absorbs more than soft tissue, giving contrast.
- Diagnostic uses: radiography (still image), fluoroscopy (real-time), angiography (vessels with contrast).
- Hazards: ionizing radiation, so exposure time and shielding matter.

## Fluoroscopy, angiography, endoscopy, diathermy
- Fluoroscopy: real-time X-ray imaging with an image intensifier for dynamic studies (e.g., swallowing, catheter guidance).
- Angiography: X-ray visualization of blood vessels after injecting contrast medium; invasive but high-resolution.
- Endoscopy: optical imaging inside the body with a flexible or rigid scope, often with a camera and light source.
- Diathermy: therapeutic use of high-frequency current or electromagnetic waves to heat tissue (surgical cutting/coagulation or deep heating).

## Computed tomography (CT)
CT reconstructs cross-sectional images from many X-ray projections.
- A rotating X-ray source and detector array measure attenuation at many angles.
- Reconstruction algorithms (filtered back-projection, iterative methods) produce slices.
- Hounsfield units express attenuation relative to water: air `-1000`, water `0`, bone `+1000`.
- Advantages: high spatial resolution, no overlap of structures; drawbacks: radiation dose and contrast sensitivity lower than MRI.

## Magnetic resonance imaging (MRI)
MRI uses nuclear magnetic resonance of hydrogen protons in a strong magnetic field.
- A static field `B0` aligns spins; RF pulses excite them; gradients spatially encode the signal.
- Relaxation times T1 and T2 give tissue contrast; different pulse sequences emphasize different tissues.
- Advantages: excellent soft-tissue contrast, no ionizing radiation; drawbacks: cost, long scan time, strong magnets, contraindications for metal implants.
- The Larmor frequency is `ω = γB0`.

## Nuclear medicine imaging: PET and SPECT
These techniques image radioactive tracers distributed in the body.
- PET: positron-emitting tracers produce annihilation photons detected in coincidence, giving functional images (e.g., FDG for metabolism).
- SPECT: single-photon emitters with a gamma camera and collimator give 3D distributions.
- Both show function (metabolism, perfusion) rather than anatomy, with lower spatial resolution than CT/MRI.
- Hybrid systems (PET-CT, SPECT-CT) combine functional and anatomical information.

## Radiation therapy
Radiation therapy uses ionizing radiation to treat disease, mainly cancer.
- External beam therapy (linacs) and brachytherapy (internal sources) deliver controlled doses.
- The goal is maximizing tumour dose while sparing normal tissue via treatment planning and fractionation.
- Imaging (CT/MRI/PET) supports planning and verification.
- Dose is measured in gray (Gy); safety and dosimetry are critical.

## Ultrasound imaging
Ultrasound uses high-frequency sound waves (typically 2–15 MHz) reflected at tissue interfaces.
- A transducer (piezoelectric) both transmits pulses and receives echoes; echo time gives depth (`d = ct/2`).
- B-mode gives 2D images; Doppler mode measures blood flow.
- Advantages: real-time, non-ionizing, low cost; drawbacks: operator dependence, poor penetration through bone/air.
- Resolution improves with higher frequency but penetration decreases.

## Quick self-check
1. What physical quantity does CT reconstruct? Answer: The X-ray attenuation distribution (linear attenuation coefficient).
2. What nuclei does MRI primarily use? Answer: Hydrogen protons.
3. What is the depth formula for ultrasound? Answer: `d = ct/2`.
