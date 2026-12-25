# Engineering Physics B (PHT110) - Module 5
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers modern photonics: the ruby laser and population inversion, the principle and recording of holograms, and the optical fibre with its numerical aperture and step-versus-graded-index designs.

## Ruby laser and population inversion
Population inversion means more atoms occupy an excited state than a lower one, which is required for stimulated emission to exceed absorption. In a three-level system, pumping must put more than half of the atoms into the metastable level.

The ruby laser uses a pink ruby rod (Al₂O₃ doped with Cr³⁺ ions) wound with a flash lamp. Key points:

- The flash lamp raises Cr³⁺ ions to excited bands, which relax non-radiatively into the metastable level.
- When inversion is achieved, stimulated emission at 694.3 nm is triggered; the polished ends form the optical cavity.
- Output is a pulsed, highly coherent, monochromatic beam.

**Exam tip:** a three-level laser needs more than 50% inversion, so it is inherently pulsed; that is why ruby lasers are not continuous-wave in the simple form.

## Holography
A hologram records the full wavefront (amplitude and phase) of light from an object.

**Recording:** laser light is split into an object beam, scattered from the object, and a coherent reference beam. Both fall on a photographic plate, and the interference pattern of the two beams is recorded.

**Reconstruction:** illuminating the developed plate with the reference beam diffracts light into two images: a virtual image in the original position and a real image. Because the recording stores phase, the scene appears three-dimensional with depth and parallax.

Three key points: coherence of source is essential; the plate stores an interference pattern, not an image; every part of the plate contains information about the whole object, so a fragment still reconstructs the scene; no lenses are needed.

## Optical fibre and numerical aperture
An optical fibre guides light by total internal reflection in a core of refractive index n₁ surrounded by a cladding of lower index n₂.

The numerical aperture (NA) measures the light-gathering ability:

NA = √(n₁² − n₂²) = n₁ sin θₐ

where θₐ is the maximum acceptance angle, given by Snell's law at the entrance face. Key points:

- Total internal reflection requires the angle at the core–cladding boundary to exceed the critical angle sin θc = n₂/n₁.
- NA determines acceptance angle and coupling efficiency; higher NA accepts more light but supports more modes.
- **Step index:** constant n₁ across the core, so rays follow zig-zag paths and modes travel at different speeds (modal dispersion). **Graded index:** n decreases toward the edge, continuously bending rays and reducing dispersion.

**Tiny example:** for n₁ = 1.5 and fractional index difference Δ = (n₁ − n₂)/n₁ = 0.0006, n₂ = 1.5 × 0.9994 = 1.4991 and NA = √(1.5² − 1.4991²) ≈ 0.052.

## Quick self-check
1. Why is population inversion necessary for laser action? — So stimulated emission outweighs absorption.
2. What does a hologram record? — The interference pattern containing amplitude and phase of the object wave.
3. What does NA measure? — It is the sine of the maximum acceptance angle, NA = √(n₁² − n₂²).
