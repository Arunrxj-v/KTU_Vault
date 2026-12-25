# BIOMEDICAL ENGINEERING (EC365) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module surveys medical imaging systems at the level of basic principles: X-ray, computed tomography, ultrasound and magnetic resonance imaging. Focus on how each modality forms an image, its block diagram and its clinical applications.

## X-ray Imaging
X-rays are high-energy electromagnetic radiation produced when fast electrons strike a metal target in a vacuum tube (bremsstrahlung plus characteristic radiation).
- Generation: cathode filament emits electrons, a high anode voltage accelerates them, and the tungsten target emits X-rays; collimation and filtration shape the beam.
- Image formation: differential attenuation (photoelectric absorption and Compton scattering) depends on tissue density and atomic number; bone attenuates more than soft tissue, so it appears white on film/detector.
- Machine: X-ray tube, high-voltage generator, collimator, detector/film, control console.
- Applications: bone fractures, chest imaging, dental radiography, angiography and fluoroscopy. Risks: ionizing radiation - use ALARA (as low as reasonably achievable).

## Computed Tomography (CT)
CT reconstructs cross-sectional images from many X-ray projections around the patient.
- Principle: an X-ray tube and detector rotate around the patient; each projection measures line integrals of attenuation (the Radon transform).
- Image reconstruction: back-projection, filtered back-projection, or iterative reconstruction; the reconstructed values are CT numbers (Hounsfield units), HU = 1000·(μ − μ_water)/μ_water, where air ≈ −1000 and bone ≈ +1000.
- Scanning system: gantry with tube and detector array, patient table, data acquisition system, computer and display; generations differ in geometry (pencil → fan → cone beam).
- Applications: head trauma, tumours, abdominal imaging, angiography. Advantages: fast, high spatial resolution; disadvantage: ionizing radiation dose.

## Ultrasonic Imaging Systems
Ultrasound uses high-frequency sound (1-20 MHz) and pulse-echo ranging: echoes from tissue impedance boundaries are detected, and depth follows from time of flight (d = c·t/2, c ≈ 1540 m/s in soft tissue).
- Basic pulse-echo system: transducer → transmitter pulse → echoes → receiver amplifier (with time-gain compensation) → display.
- A-scan: amplitude vs depth (echo spikes) - used in ophthalmology.
- B-scan: brightness-modulated 2D image formed by sweeping the beam.
- M-scan: motion mode, displays moving structures vs time - used in echocardiography.
- Real-time systems: mechanical or electronic scanning at >20 frames/s; probes include linear array, curved/convex array, phased array and mechanical annular types.
- **Exam tip:** explain time-gain compensation and why d = ct/2 (round trip).

## Magnetic Resonance Imaging (MRI)
MRI uses nuclear magnetic resonance of hydrogen nuclei in a strong magnetic field.
- Basic NMR components: large superconducting magnet (B₀, typically 1.5-3 T), gradient coils (spatial encoding), RF coils (excitation and reception), computer and reconstruction.
- Principle: protons align with B₀; an RF pulse at the Larmor frequency ω₀ = γB₀ tips them; relaxation times T1 and T2 differ between tissues and give contrast.
- Biological effects: no ionizing radiation; concerns are heating, ferromagnetic projectiles and interactions with implants - strict screening is essential.
- Advantages: excellent soft-tissue contrast, multi-planar imaging, no ionizing radiation. Disadvantages: cost, long scan time, contraindications for metal implants, motion sensitivity.

## Quick self-check
1. Why is CT reconstruction called "back-projection"? - Attenuation values from each projection are smeared back along their ray paths and summed to reconstruct the slice.
2. What does the M-mode ultrasound display? - Moving structures along one line versus time, e.g. heart valves.
3. State two advantages of MRI over CT. - No ionizing radiation and superior soft-tissue contrast.
