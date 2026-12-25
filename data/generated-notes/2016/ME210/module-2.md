# Metallurgy And Materials Engineering (ME210) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
From a perfect lattice, this module moves to real materials: how a melt crystallises into grains, how grain size strengthens a metal, how crystal defects and dislocations control deformation, and how microstructure is observed and how atoms diffuse.

## Mechanism of crystallisation
**Definition:** crystallisation is the formation and growth of an ordered solid phase from the melt by nucleation and growth.

- **Homogeneous nucleation** forms nuclei directly from the liquid by fluctuations; **heterogeneous nucleation** occurs at mould walls or impurities and needs far less undercooling.
- **Undercooling** (the difference between melting and actual transformation temperature) supplies the driving force.
- Crystals grow dendritically along preferred directions; arms meet and form irregular grain boundaries.

## Grain size and Hall-Petch
Grain boundaries impede dislocation motion, so finer grains mean higher strength and often better toughness, creep resistance and surface finish.

The **Hall-Petch relation** is \(\sigma_y = \sigma_0 + k_y d^{-1/2}\), where \(d\) is mean grain diameter, \(\sigma_0\) the intrinsic lattice friction stress and \(k_y\) a strengthening constant.

- Grain size can be measured by comparison charts, intercept counting or planimetric methods.
- Grain shape, distribution and orientation also affect strength and anisotropy.

**Exam tip:** halving grain size increases strength by \(k_y(\sqrt{2}-1)/\sqrt{d}\) - do a simple numerical substitution rather than memorising results.

## Crystal imperfections and dislocations
**Definition:** imperfections are deviations from the perfect periodic lattice.

- **Point defects:** vacancies, interstitials and substitutional impurities - they affect diffusion and electrical properties.
- **Line defects (dislocations):** edge, screw and mixed. Their magnitude and direction is the **Burgers vector** \(b\).
- **Planar defects:** grain boundaries, twin boundaries, stacking faults and surfaces.
- **Volume defects:** voids and inclusions.

Dislocations multiply from sources such as the **Frank-Read source**; a dense "forest" of dislocations raises strength. Higher dislocation density means a harder, less ductile metal - the basis of work hardening.

High-angle grain boundaries (misorientation above about 15 degrees) are less mobile than low-angle boundaries. The driving force for grain growth is the reduction of grain-boundary energy, which is exploited in heat treatment.

## Microstructure observation and X-ray diffraction
Metallographic samples are ground, polished and etched; the etchant attacks boundaries or certain phases and reveals grain size and microstructure by reflected light microscopy.

**X-ray diffraction (Bragg's law):** \(n\lambda = 2d\sin\theta\), where \(d\) is the interplanar spacing. By measuring \(\theta\) for known \(\lambda\), \(d\) is found and the crystal structure identified. **SEM** images surface topography and microstructure; **TEM** reveals dislocations and internal structure at very high resolution.

## Diffusion in solids
**Definition:** diffusion is the net transport of atoms by thermally activated jumps - by vacancy or interstitial mechanisms.

- **Fick's first law:** \(J = -D\, dC/dx\) (steady-state flux).
- **Fick's second law:** \(\partial C/\partial t = D\,\partial^2 C/\partial x^2\) (non-steady state).
- \(D = D_0\exp(-Q/RT)\), where \(Q\) is activation energy - diffusion rises strongly with temperature.

Applications include heat treatment (carburising, nitriding), sintering, oxidation, welding and dopant diffusion in semiconductors.

**Exam tip:** for a carburising problem, use the error-function solution \( (C_x-C_0)/(C_s-C_0) = 1-\mathrm{erf}(x/2\sqrt{Dt}) \) and read erf values from the table.

## Quick self-check
1. *Why does refining grain size increase yield strength?* More grain boundary area impedes dislocation pile-ups, as expressed by Hall-Petch.
2. *Write Bragg's law and define its terms.* \(n\lambda = 2d\sin\theta\) - order, wavelength, interplanar spacing, Bragg angle.
3. *State Fick's first law.* \(J = -D\,dC/dx\): flux is proportional to the concentration gradient.
