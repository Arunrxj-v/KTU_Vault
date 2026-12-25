# THERMODYNAMICS (MRT202) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module covers pure substances and their phase-change behaviour, read from property diagrams and steam tables, and the equations of state for ideal and real gases. It then develops the general thermodynamic relations, closing with throttling and the Joule-Thomson coefficient.

## Pure Substances and Phase Transformations

- A **pure substance** has a fixed chemical composition throughout (water, nitrogen).
- During a phase change at constant pressure the temperature stays at the saturation value while volume changes.
- **Triple point:** solid, liquid and vapour coexist in equilibrium (water: 0.01 °C, 0.611 kPa). **Critical point:** no distinction between liquid and vapour (water: 374.14 °C, 22.089 MPa).
- States: compressed liquid, saturated liquid, saturated mixture, saturated vapour, superheated vapour.
- **Dryness fraction:** x = m_vapour / (m_liquid + m_vapour).

## Property Diagrams: T-v, p-v and p-T

- **p-T diagram:** phase-boundary lines meeting at the triple point; the fusion line for water slopes negatively.
- **T-v diagram:** the vapour dome with constant-pressure lines and the critical point.
- **p-v diagram:** saturated liquid and vapour lines form the dome; isotherms are horizontal inside it and smooth above the critical point.
- **Saturation pressure** is the pressure at which a pure substance boils at a given temperature.

**Exam tip:** On any diagram you draw, label the dome and mark the triple and critical points.

## T-s, h-s (Mollier) Diagrams; Dryness Fraction; Steam Tables

- **h-s (Mollier) chart:** isobars and isotherms are read directly, which suits nozzle and throttling calculations.
- Using the dryness fraction: v = v_f + x v_fg; u = u_f + x u_fg; h = h_f + x h_fg; s = s_f + x s_fg.
- **Steam tables** give saturated properties (by pressure and temperature) and superheated properties.
- Example: at 1 bar, h_f ≈ 417.5 and h_fg ≈ 2257.9 kJ/kg, so h ≈ 2449.6 kJ/kg at x = 0.9.

## Ideal Gas Equation; Characteristic and Universal Gas Constants

- pV = mRT or pv = RT; also pV = n R_u T.
- The **universal gas constant** R_u = 8.314 kJ/(kmol·K); the **characteristic gas constant** R = R_u/M (0.287 kJ/(kg·K) for air).

## Real Gases and Equations of State; Compressibility Factor

- Deviations arise from intermolecular forces and molecular volume, especially near saturation and the critical point.
- **Compressibility factor:** Z = pv/RT; Z = 1 for an ideal gas, Z < 1 when attraction dominates, Z > 1 when repulsion dominates.
- Reduced properties p_R = p/p_c and T_R = T/T_c; the principle of corresponding states gives Z ≈ f(p_R, T_R) on a generalized chart.
- **van der Waals equation:** (p + a/v²)(v - b) = RT, where a accounts for intermolecular attraction and b for molecular volume.

## General Thermodynamic Relations: Helmholtz and Gibbs Functions; Maxwell Relations; Tds Equations

- **Helmholtz function:** A = U - TS, with dA = -S dT - p dV.
- **Gibbs function:** G = H - TS, with dG = -S dT + V dp.
- **Maxwell relations:** (∂s/∂v)_T = (∂p/∂T)_v, (∂s/∂p)_T = -(∂v/∂T)_p, (∂T/∂v)_s = -(∂p/∂s)_v, (∂T/∂p)_s = (∂v/∂s)_p.
- **T ds equations:** T ds = du + p dv and T ds = dh - v dp.

## Throttling Process and Joule-Thomson Coefficient

- **Throttling:** flow through a restriction with q = 0, w = 0 and negligible KE/PE changes, so h₁ = h₂ (isenthalpic).
- **Joule-Thomson coefficient:** μ_JT = (∂T/∂p)_h.
- μ_JT > 0 gives cooling on expansion (most gases below the inversion temperature); μ_JT < 0 gives heating; μ_JT = 0 at the inversion temperature.
- For an ideal gas μ_JT = 0, so throttling causes no temperature change.

**Exam tip:** Throttling is isenthalpic, not isentropic, and produces no temperature change for an ideal gas.

## Quick self-check

1. What is the dryness fraction? - x = mass of vapour / total mass of the mixture.
2. How does the van der Waals equation improve on the ideal gas model? - It adds molecular volume (b) and attraction (a).
3. What is the Joule-Thomson coefficient of an ideal gas? - Zero, so throttling causes no temperature change.
