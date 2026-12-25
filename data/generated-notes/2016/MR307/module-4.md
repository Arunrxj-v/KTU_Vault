# Thermodynamics (MR307) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with pure substances and their phase changes, property diagrams and steam tables, ideal and real gas behaviour, and general thermodynamic relations including Maxwell's relations, the Tds equations and throttling.

## Pure substances and phase transformations
A pure substance has a fixed chemical composition throughout (water, nitrogen, CO2). Heating ice at constant pressure gives solid → melting (fusion) → liquid → vaporisation → vapour → superheating. During a phase change at constant pressure the temperature stays constant until the change completes. The triple point is where solid, liquid and vapour coexist in equilibrium (water: 273.16 K, 0.00611 bar); the critical point is where liquid and vapour become indistinguishable (water: 647.1 K, 220.6 bar). The latent heat of vaporisation is hfg = hg − hf.

## Property diagrams and steam tables
On a p-v diagram the constant-temperature lines are horizontal through the two-phase region and meet at the critical point; on a T-v diagram the saturated-liquid and saturated-vapour lines meet there; the p-T diagram shows fusion, vaporisation and sublimation lines meeting at the triple point. Saturation pressure and temperature are paired. The T-s and h-s (Mollier) diagrams show steam processes. Dryness fraction x = m_vapour/m_total = (v − vf)/(vg − vf) = (h − hf)/hfg. Mixture properties: v = vf + x(vg − vf), h = hf + x·hfg, s = sf + x·sfg. Superheated properties come from superheated tables.

## Ideal gas equation and gas constants
The ideal gas obeys pV = mRT, where R is the characteristic gas constant R = R̄/M, R̄ = 8.314 kJ/kmol·K is the universal gas constant and M the molar mass (air: M = 28.97, R = 0.287 kJ/kg·K). The model assumes negligible intermolecular forces and molecular volume. Specific heats cp and cv have γ = cp/cv, and for an ideal gas cp − cv = R.

## Real gases and equations of state
Real gases deviate from the ideal model at high pressure and near saturation. The van der Waals equation is (p + a/v²)(v − b) = RT, where a accounts for intermolecular attraction and b for molecular volume. The compressibility factor Z = pv/RT measures the deviation (Z = 1 ideal; Z < 1 when attraction dominates; Z > 1 when volume effects dominate). The principle of corresponding states plots Z against reduced pressure and temperature.

## General thermodynamic relations
The Helmholtz free energy is A = U − TS and the Gibbs free energy is G = H − TS. For a reversible process at constant T the work is −ΔA; at constant T and p the useful work is −ΔG. Maxwell's relations follow from the exact differentials du = Tds − pdv and dh = Tds + vdp:
- (∂T/∂v)s = −(∂p/∂s)v
- (∂T/∂p)s = (∂v/∂s)p
- (∂s/∂v)T = (∂p/∂T)v
- (∂s/∂p)T = −(∂v/∂T)p

The Tds equations are Tds = du + pdv, Tds = dh − vdp, and Tds = cv dT + T(∂p/∂T)v dv = cp dT − T(∂v/∂T)p dp.

## Throttling and Joule-Thomson coefficient
Throttling (flow through a porous plug or partly closed valve) is adiabatic with no work, so h1 = h2 (isenthalpic). The Joule-Thomson coefficient μJT = (∂T/∂p)h measures the temperature change. For an ideal gas μJT = 0; for most real gases at ordinary conditions μJT > 0 (cooling on expansion), which is the basis of refrigeration, while at high temperature μJT < 0 (warming). The inversion temperature separates these regions.

## Quick self-check
1. What is the dryness fraction? - The mass fraction of vapour in a liquid-vapour mixture.
2. What is the difference between R and R̄? - R̄ is the universal gas constant per kmol; R = R̄/M is per unit mass.
3. Is throttling isenthalpic? - Yes, for steady adiabatic flow with no work.
