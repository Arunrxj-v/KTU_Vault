# Nano And Micro Manufacturing (221EME044) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the core microfabrication sequence used for integrated circuits and micro-devices: wafer preparation, oxidation, lithography, doping and thin-film deposition, with a focus on photolithography.

## Wafer preparation and oxidation

Starting material is usually a single-crystal silicon wafer, sliced from a Czochralski-grown ingot and polished to a mirror finish.

Key points:
- Common diameters: 100–300 mm; crystal orientation (100), (111) affects processing.
- **Thermal oxidation** grows SiO₂: dry oxidation is slow and dense; wet oxidation (steam) is faster.
- Deal–Grove model describes oxide growth:
\[
x^2 + A x = B(t+\tau)
\]
where \(x\) is oxide thickness, and \(A\), \(B\), \(\tau\) depend on temperature, ambient and orientation.
- Oxidation consumes silicon (~44% of oxide thickness lies below the original surface).

**Exam tip:** Remember that SiO₂ is used as a mask, insulator and passivation layer.

## Photolithography

Lithography transfers a mask pattern into a photosensitive resist.

Process steps:
1. Wafer cleaning and priming (adhesion promoter).
2. Spin coating resist (thickness depends on spin speed).
3. Soft bake (remove solvent).
4. Alignment and exposure through a mask.
5. Post-exposure bake.
6. Development (dissolve exposed or unexposed resist).
7. Hard bake and inspection.

Key points:
- **Positive resist:** exposed areas dissolve. **Negative resist:** exposed areas cross-link and remain.
- Resolution limit for projection lithography:
\[
R = k_1 \frac{\lambda}{NA}, \qquad \text{depth of focus} \approx k_2 \frac{\lambda}{NA^2}
\]
where \(\lambda\) is wavelength, NA numerical aperture, \(k_1\) a process factor.
- Techniques: contact/proximity, projection, deep UV, electron-beam lithography, nanoimprint.

Tiny example: with \(\lambda = 193\) nm, NA = 0.9 and \(k_1 = 0.4\), resolution ≈ 86 nm.

**Exam tip:** Resolution improves with shorter wavelength and higher NA, but depth of focus shrinks accordingly – an important trade-off.

## Doping: diffusion and ion implantation

Doping introduces controlled impurities (e.g. phosphorus donor, boron acceptor) to change conductivity.

Key points:
- **Diffusion:** dopant spreads at high temperature; profile follows complementary error function or Gaussian.
- **Ion implantation:** accelerated ions penetrate the wafer; dose and energy control concentration and depth. Requires annealing to repair damage.
- Junction depth and sheet resistance are the key parameters.

## Thin-film deposition

- **CVD (chemical vapour deposition):** chemical reaction of gases at the surface; good conformality (e.g. polysilicon, SiO₂, Si₃N₄). Variants: LPCVD, PECVD.
- **PVD (physical vapour deposition):** evaporation or sputtering; directional.
- **ALD (atomic layer deposition):** self-limiting surface reactions, one atomic layer at a time – excellent thickness control.

Key points:
- Film uniformity, adhesion, stress and conformality are key quality attributes.
- Deposition is followed by patterning (lithography + etching).

## Etching

- **Wet etching:** chemical dissolution, isotropic (unless orientation-dependent), selective.
- **Dry etching:** plasma-based reactive ion etching (RIE), anisotropic, better for fine features.

Key metrics: etch rate, selectivity, anisotropy, uniformity, damage.

\[
\text{Anisotropy} = 1 - \frac{\text{lateral etch rate}}{\text{vertical etch rate}}
\]

**Exam tip:** For a "describe the IC fabrication sequence" question, chain: oxidation → lithography → etching → doping → deposition → metallisation → passivation.

## Quick self-check
1. What does the Deal–Grove model describe? — Thermal oxide growth kinetics as a function of time and temperature.
2. Positive vs negative resist? — Positive: exposed regions are removed; negative: exposed regions remain.
3. Why is dry etching preferred for fine features? — It is anisotropic, giving near-vertical sidewalls.

