# Engineering Chemistry (CYT100) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers spectroscopic techniques used to probe molecular structure: the electromagnetic spectrum and energy levels, UV-Visible absorption, infrared vibrational spectroscopy, and proton NMR. It emphasizes the physical principle, the information obtained, and simple numerical problems.

## Electromagnetic Spectrum and Molecular Energy Levels
- The EM spectrum runs from radio waves through microwave, IR, visible, UV, X-rays to gamma rays; energy `E = hν = hc/λ` increases with frequency.
- A molecule has electronic, vibrational, rotational and translational energy levels; electronic transitions need UV-visible, vibrational transitions need IR, rotational need microwave.
- Absorption occurs when photon energy matches an energy-level gap: `ΔE = hν`.

## Beer-Lambert Law
- `A = εcl` (or `A = log(I0/I)`), where `A` is absorbance, `ε` molar absorptivity, `c` concentration and `l` path length.
- It holds for dilute solutions and monochromatic light; deviations occur at high concentration or with chemical equilibria.
- Numerical: if `A1 = εc1l` and `A2 = εc2l` under identical conditions, `c2 = c1 A2/A1`. For `c1 = 0.08 M`, `A1 = 0.012`, `A2 = 0.084`: `c2 = 0.08 × 0.084/0.012 = 0.56 M`.

## UV-Visible Spectroscopy
- Principle: molecules absorb UV/visible photons and excite electrons from occupied to unoccupied molecular orbitals; a plot of absorbance versus wavelength is the spectrum.
- Electronic transitions, in increasing energy: `σ → σ*` (high energy, saturated molecules), `n → σ*`, `π → π*`, `n → π*` (carbonyls).
- Ethane shows only `σ → σ*` (far UV); butadiene has conjugated `π → π*` at longer wavelength; benzene shows `π → π*` bands near 180-260 nm; hexatriene, with more conjugation, absorbs at longer wavelength still.
- Instrumentation: light source (deuterium for UV, tungsten for visible), monochromator, sample and reference cuvettes, detector, recorder.
- Applications: quantitative analysis, detection of conjugation, kinetic studies, purity checks.

## IR Spectroscopy
- Principle: absorption of IR radiation excites vibrational transitions; a molecule absorbs only if the vibration changes its dipole moment (IR-active).
- Number of vibrational modes for a non-linear molecule with `N` atoms: `3N - 6`; for a linear molecule: `3N - 5`. CO2 (linear, 3 atoms) has 4 modes; H2O (non-linear) has 3.
- CO2 modes: symmetric stretch (IR-inactive, no dipole change), asymmetric stretch and bending (IR-active). H2O: symmetric stretch, asymmetric stretch and bend are all IR-active.
- Diatomic molecule: `ν = (1/2π)√(k/μ)`, with reduced mass `μ = m1m2/(m1+m2)`. Given the absorption frequency and masses, `k = 4π²ν²μ` - a typical numerical question.
- Applications: identifying functional groups (O-H broad ~3300 cm-1, C=O ~1700, C-H ~2900), polymer and pharmaceutical identification.

## 1H NMR Spectroscopy
- Principle: nuclei with spin (1H) align in a magnetic field; radio-frequency radiation flips them between states. `ΔE = hν = γħB0/(2π)`, so stronger field requires higher frequency (e.g., 60 MHz at 1.41 T, 400 MHz at 9.4 T).
- Chemical shift: the position relative to TMS, `δ` in ppm, reflects the electron environment; deshielded protons shift downfield.
- Spin-spin splitting: neighboring non-equivalent protons split a signal into `n+1` lines (first-order); the separation is the coupling constant `J` in Hz.
- CH3CH2CH2Br: three groups - triplet (CH3, adjacent CH2), sextet (middle CH2), triplet (CH2Br).
- CH3CH(Br)CH3: a doublet for the two equivalent CH3 groups and a septet for the CH proton.
- The two isomers are distinguished by their splitting patterns and chemical shifts.
- Applications: structure elucidation, MRI (magnetic resonance imaging of proton density in tissue, using field gradients and no ionizing radiation).

## Quick self-check
1. State the Beer-Lambert law. - `A = εcl`.
2. How many vibrational modes does H2O have? - Three (`3N-6` with N = 3).
3. What does the `n+1` rule predict? - A proton adjacent to n equivalent protons appears as `n+1` peaks.
