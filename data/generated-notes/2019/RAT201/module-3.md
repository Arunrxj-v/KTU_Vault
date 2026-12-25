# Processing And Properties Of Materials (RAT201) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers atomic transport and phase change: diffusion, solid solutions, and the microstructures produced by heat treatment. It connects the defect picture from Module 1 to the processing of engineering materials.

## Diffusion and Fick's laws
Diffusion is the net movement of atoms driven by a concentration gradient (or a chemical potential gradient).

- Fick's first law (steady state): J = -D (dC/dx), where J is flux, D the diffusion coefficient, and dC/dx the concentration gradient.
- Fick's second law (non-steady state): ∂C/∂t = D ∂²C/∂x² in one dimension; it gives the penetration profile C(x,t) during carburising or nitriding.
- D = D_0 exp(-Q/RT): diffusion rises strongly with temperature and is faster along grain boundaries and dislocations.
- Substitutional diffusion needs vacancies; interstitial diffusion (C, N, H) is much faster.

**Past KTU question:** Explain Fick's second law for non-steady-state diffusion; state Fick's second law.

**Exam tip:** For a carburising case, a common solution is (C_s - C_x)/(C_s - C_0) = erf(x / 2√(Dt)).

## Solid solutions and Hume-Rothery's rule
A solid solution is a single-phase crystal containing two or more elements. Substitutional solutions form readily when the Hume-Rothery conditions hold:

- Similar atomic radii (difference < about 15%).
- Same crystal structure.
- Similar electronegativity.
- Similar valence.

If these conditions fail, intermediate compounds or multiphase structures are favoured instead.

**Past KTU question:** Explain Hume-Rothery's rule; state Hume-Rothery's rule.

**Exam tip:** Nickel alloys illustrate this: Ni with Cu, Cr, Fe, and Mo forms wide solid solutions that give corrosion and high-temperature resistance (turbine blades, superheaters, chemical plant). State three applications of nickel alloys.

## Microstructure, grain size and phase transformations
Microstructure is the arrangement of phases, grains, and defects observable by microscopy; grain size is measured by the lineal intercept or ASTM grain-size number N = 2^(n-1).

- Grain boundaries and second-phase particles determine strength, toughness, and corrosion resistance.
- Heat treatment controls microstructure: annealing coarsens grains, normalising refines them, and quenching produces martensite.
- Grain size affects Hall-Petch strength, diffusion paths, and magnetic properties.

**Past KTU question:** Explain microstructure and grain size of materials.

**Exam tip:** ASTM grain size number increases as grains get smaller: n = 1 gives the coarsest.

## CCT and TTT diagrams
Continuous Cooling Transformation (CCT) diagrams plot cooling curves on a temperature-time axis together with the start and finish of transformation.

- Slow cooling gives coarse pearlite; intermediate cooling gives bainite; fast quenching gives martensite.
- The critical cooling rate is the slowest rate that avoids diffusion-controlled transformation and forms martensite.
- CCT differs from TTT because transformation occurs during continuous cooling, so the curves shift to longer times and lower temperatures.
- The diagram is used to choose quench media and to explain hardness distribution in weld heat-affected zones.

**Past KTU question:** Explain the significance of CCT diagram.

**Exam tip:** Martensite forms below M_s; retained austenite remains below M_f.

## Surface hardening and heat treatment
Surface treatments harden the skin while leaving a tough core.

- Carburising: add carbon at 850-950 °C in a carbon-rich atmosphere, then quench; a carbon gradient gives a hard case.
- Nitriding: add nitrogen at 500-550 °C in ammonia (often on nitriding steels); no quench is needed, and it forms hard nitrides with little distortion.
- Induction hardening: rapid heating by eddy currents, then spray quenching; fast and selective.
- Electron beam hardening: a focused electron beam melts or austenitises a small spot with minimal distortion.

**Past KTU question:** Explain the difference between carburising and nitriding; describe the process of nitriding; write three applications of nitriding; explain induction hardening and electron beam hardening.

**Exam tip:** Nitriding gives a harder, more wear-resistant case with less distortion; carburising gives a deeper, tougher case.

## Quick self-check
1. Which Fick law applies to a carburising case? - Fick's second law (non-steady state).
2. State the radius-to-electronegativity condition of Hume-Rothery. - Electronegativities should be similar.
3. What quench product forms if the critical cooling rate is exceeded? - Martensite.
