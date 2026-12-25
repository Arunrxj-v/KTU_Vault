# Thermodynamics (ME205) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with real substances: phase-change behaviour and property diagrams, steam tables and dryness fraction, ideal-gas relations and their corrections, and the general thermodynamic relations (Maxwell, Tds, throttling).

## Pure substances and phase transformations
- A **pure substance** has a fixed chemical composition but may occur in several phases (solid, liquid, gas).
- Phase transitions: solid-liquid (melting), liquid-vapour (vaporisation/condensation), solid-vapour (sublimation).
- **Triple point:** the unique state where all three phases coexist in equilibrium (water: 0.01 °C, 0.6117 kPa).
- **Critical point:** the end of the vaporisation line; above it there is no distinction between liquid and vapour.
- During phase change at constant pressure the temperature stays constant while heat is added: sensible heat changes temperature, latent heat changes phase.

## Property diagrams: T-v, p-v and p-T
- **T-v diagram:** constant-pressure lines with saturated liquid and vapour curves meeting at the critical point - the vapour dome.
- **p-v diagram:** the saturation dome plus isotherms; inside the dome the isotherms are horizontal, above it they bend.
- **p-T diagram:** the phase diagram with the triple point and three coexistence curves separating solid, liquid and vapour regions.
- **Compressed liquid:** below the saturation temperature at that pressure. **Superheated vapour:** above it. **Wet mixture:** inside the dome.

## Saturation, T-s and h-s (Mollier) diagrams, dryness fraction, steam tables
- **Saturation pressure and temperature** are paired: at each pressure there is a unique boiling temperature.
- **T-s diagram:** the vapour dome with constant-pressure lines; the area under a reversible process gives heat.
- **h-s (Mollier) chart:** isenthalpic lines (throttling) are horizontal; useful for nozzles, turbines and steam processes.
- **Dryness fraction** x = m_v/(m_l + m_v), the mass fraction of vapour in a wet mixture.
- Wet-mixture properties: v = v_f + x(v_g - v_f), u = u_f + x u_fg, h = h_f + x h_fg, s = s_f + x s_fg.
- Steam tables give saturated, superheated and compressed-liquid properties, read by pressure or temperature.
- **Exam tip:** Identify the state first - compressed liquid, saturated mixture or superheated vapour - then pick the right table.

## Ideal gas equation, gas constants, deviations and equations of state
- **Ideal gas law:** pV = nRT = mR_specificT, or pv = RT.
- **Universal gas constant** R_u = 8.314 kJ/(kmol·K); specific gas constant R = R_u/M (air: 0.287 kJ/(kg·K)).
- Deviations from ideal behaviour occur near saturation and the critical point; the **compressibility factor** Z = pv/(RT) measures them: Z = 1 ideal, Z < 1 attraction-dominated, Z > 1 repulsion-dominated.
- **van der Waals equation:** (p + a/v²)(v - b) = RT - a accounts for intermolecular attraction, b for molecular volume.

## General thermodynamic relations: Helmholtz and Gibbs, Maxwell, Tds
- **Helmholtz free energy** A = U - TS; dA = -S dT - p dV.
- **Gibbs free energy** G = H - TS; dG = -S dT + V dp.
- Fundamental relations: dU = T dS - p dV and dH = T dS + V dp.
- **Maxwell relations** (from equality of mixed derivatives):
(∂T/∂V)_S = -(∂p/∂S)_V, (∂T/∂p)_S = (∂V/∂S)_p,
(∂S/∂V)_T = (∂p/∂T)_V, (∂S/∂p)_T = -(∂V/∂T)_p.
- **Tds equations:** T ds = du + p dv = dh - v dp.

## Throttling and Joule-Thomson coefficient
- **Throttling:** flow through a restriction (valve, porous plug) with q ≈ 0, w ≈ 0 and negligible kinetic and potential changes, so h₁ = h₂ (isenthalpic).
- **Joule-Thomson coefficient** μ_JT = (∂T/∂p)_h; positive μ means cooling on pressure drop, negative means heating.
- The **inversion temperature** separates the two regions; below it a gas cools on throttling (used in refrigeration). For an ideal gas μ = 0 exactly.
- **Exam tip:** Throttling of an ideal gas produces no temperature change; real-gas cooling depends on the sign of μ.

## Quick self-check
1. What is the dryness fraction of saturated liquid? - x = 0 (x = 1 for saturated vapour).
2. What does Z = 1 imply? - Ideal-gas behaviour.
3. Is throttling isenthalpic or isentropic? - Isenthalpic (h constant).
