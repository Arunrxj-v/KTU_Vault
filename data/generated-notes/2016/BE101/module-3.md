# Introduction to Electrical Engineering (BE101) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module extends circuit ideas to magnetic circuits: magnetomotive force drives flux through a path whose opposition is reluctance. It compares electric and magnetic circuits, then analyses series magnetic circuits, parallel magnetic circuits and circuits with air gaps - the basis of transformers, inductors and rotating machines.

## Magnetic Quantities
- **Magnetomotive force (mmf):** $F = NI$ ampere-turns - the magnetic driving force produced by a coil of $N$ turns carrying current $I$.
- **Flux ($\Phi$):** the total magnetic field crossing a surface, in webers (Wb); flux density $B = \Phi/A$ in tesla (T).
- **Reluctance ($\mathcal{R}$):** the opposition of a magnetic path to flux, $\mathcal{R} = l/(\mu A)$ in A/Wb, where $l$ is path length, $A$ cross-section and $\mu$ permeability.
- **Permeability:** $\mu = \mu_r\mu_0$, with $\mu_0 = 4\pi \times 10^{-7}$ H/m and relative permeability $\mu_r$ of the order of hundreds for ferromagnetic materials.
- **Hopkinson's law:** $\Phi = F/\mathcal{R}$, analogous to Ohm's law.

## Comparison of Electric and Magnetic Circuits
| Electric circuit | Magnetic circuit |
|---|---|
| emf $E$ drives current | mmf $F = NI$ drives flux |
| current $I$ | flux $\Phi$ |
| resistance $R = \rho l/A$ | reluctance $\mathcal{R} = l/(\mu A)$ |
| $E = IR$ | $F = \Phi\mathcal{R}$ |

Differences: magnetic flux is not a flow of charge; reluctance is non-linear because $\mu$ varies with flux (saturation); there is no magnetic insulator analogous to an electric insulator - air still conducts flux, only with low permeability.

## Series Magnetic Circuits
- The same flux passes through every part: $\Phi$ is common.
- Total reluctance is the sum of the parts: $\mathcal{R}_{eq} = \mathcal{R}_1 + \mathcal{R}_2 + \cdots$.
- The total mmf is the sum of the mmf drops: $NI = \Phi(\mathcal{R}_1 + \mathcal{R}_2) = H_1l_1 + H_2l_2$.
- For a composite core (iron + air gap): $NI = H_c l_c + H_g l_g$, with $H = B/\mu$ in each part.

## Parallel Magnetic Circuits
- The mmf is common across parallel paths while flux divides: $\Phi = \Phi_1 + \Phi_2$.
- Equivalent reluctance follows the parallel-resistance rule: $1/\mathcal{R}_{eq} = 1/\mathcal{R}_1 + 1/\mathcal{R}_2$.
- Kirchhoff-like laws apply: magnetic flux is conserved at junctions (flux conservation, $\nabla \cdot B = 0$) and the mmf around a closed path equals the enclosed current (Ampere's circuital law).

## Magnetic Circuits with Air Gaps
- An air gap has $\mu_r \approx 1$, so its reluctance is much larger than the iron path of the same length.
- Most of the mmf is therefore spent across the gap: $H_g l_g = B l_g/\mu_0$.
- Fringing at the gap increases the effective area slightly; ignoring it gives the ideal estimate.
- Small gaps are deliberately used to keep the flux density below saturation.

**Exam tip:** In numerical problems always keep flux in Wb, lengths in m and $\mu_0 = 4\pi \times 10^{-7}$ H/m; a factor-of-10 error usually comes from cm-to-m conversion.

## Quick self-check
1. Write Hopkinson's law. - $\Phi = F/\mathcal{R}$.
2. Why does an air gap dominate the reluctance of a magnetic core? - Because $\mu_0 \ll \mu_r\mu_0$ for iron.
3. A coil of 500 turns carries 0.2 A. What is the mmf? - $F = NI = 100$ ampere-turns.
