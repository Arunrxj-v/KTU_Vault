# Transport Phenomena in Processes (CH401) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module develops mass transport: Fick's law and the shell mass balance, diffusion in gases, liquids and solids, mass-transfer coefficients between phases, and the case where diffusion is coupled with chemical reaction. It mirrors the momentum and energy modules so the same solution methods apply.

## Diffusion and Fick's law
Molecular diffusion is the net movement of species caused by a concentration gradient. For a binary mixture:

J_A = -D_AB dc_A/dy (molar flux relative to the molar average velocity)

- D_AB is the diffusivity (m²/s); it is larger in gases (~10⁻⁵), smaller in liquids (~10⁻⁹), and smallest in solids.
- In gases, D_AB rises with temperature roughly as T^1.5-1.8 and falls with pressure as 1/P (Chapman-Enskog, Fuller correlations).
- Equimolar counter-diffusion gives N_A = -N_B, while diffusion of A through stagnant B gives N_A = (D_AB P/RT L) ln((1 - y_AL)/(1 - y_A0)) - a drift factor (1 - y_A) appears.

**Exam tip:** distinguish molar flux N_A (absolute, includes bulk flow) from J_A (diffusive). For dilute mixtures they nearly coincide; for concentrated mixtures the difference matters.

## Shell mass balance
The procedure is identical to the momentum and energy cases:

1. Take a thin shell of thickness Δy.
2. Write: moles in - moles out + generation = accumulation (zero at steady state, no reaction in the simple case).
3. Insert Fick's law, divide by the shell volume, let Δy → 0.
4. Integrate with boundary conditions (surface concentration, bulk concentration, symmetry or no-flux condition).

For a stagnant film of thickness L with constant c_A at each boundary, the result is a linear concentration profile and constant flux N_A = D_AB (c_A0 - c_AL)/L. With a homogeneous first-order reaction (e.g. diffusion in a porous catalyst), the balance becomes D d²c/dy² - k c = 0, whose solution involves cosh/sinh or exponentials and a Thiele modulus φ = L√(k/D).

## Mass-transfer coefficients
In convective mass transfer, the flux at the interface is written N_A = k_c (c_Ab - c_As), with k_c the mass-transfer coefficient (m/s), analogous to h.

- Film theory: a stagnant film of thickness δ gives k_c = D/δ.
- Penetration theory: k_c ∝ √(D/πt) for short contact times.
- Surface-renewal theory: elements of surface are periodically replaced by fresh fluid.
- Dimensionless groups: Sh = k_c L/D, Sc = ν/D, and correlations such as Sh = 0.023 Re^0.83 Sc^0.33 for turbulent pipe flow.

**Exam tip:** mass-transfer coefficients depend on the flow, like h. Know Sh, Sc and the analogues Nu and Pr.

## Interphase mass transfer and overall coefficients
When a solute moves from a bulk gas into a bulk liquid, interface resistances combine. Using x, y mole fractions and Henry's law y* = m x:

- Local coefficients: N_A = k_y (y - y_i) = k_x (x_i - x).
- Overall gas coefficient: N_A = K_y (y - y*), with 1/K_y = 1/k_y + m/k_x.
- Overall liquid coefficient: 1/K_x = 1/k_x + 1/(m k_y).

The relative magnitude of 1/k_y and m/k_x tells you which phase controls. If the gas film resistance dominates, the process is gas-film controlled, and the design should focus on improving gas-side contact.

## Diffusion with chemical reaction
Combining Fick's law with a reaction rate modifies the flux and the profile:

- Instantaneous (very fast) reaction: the reaction plane model, with flux enhanced relative to pure diffusion.
- First-order slow reaction: enhancement factor E = φ / tanh φ, for φ = L√(k/D).
- Heterogeneous reaction at a surface: N_A = k_g (c_Ab - c_As) = k_s c_As, giving an overall rate combining film and surface resistance.

**Exam tip:** the enhancement factor expresses how much reaction increases mass transfer; E → 1 for slow reaction (diffusion-controlled), E → φ for fast reaction.

## Quick self-check
1. **State Fick's law and its units.** Answer: J_A = -D_AB dc_A/dy, with D_AB in m²/s and J_A in mol/(m²·s).
2. **What is Henry's law used for in interphase mass transfer?** Answer: relating interface mole fractions y* = m x so the two film resistances can be added into an overall coefficient.
3. **Why does a first-order reaction in a porous pellet reduce the effective diffusion rate?** Answer: the reactant is consumed while diffusing, lowering concentration and flux; the Thiele modulus quantifies the effect.
