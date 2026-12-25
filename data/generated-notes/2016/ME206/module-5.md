# Fluid Machinery (ME206) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module covers compressors, starting with their classification, then the reciprocating compressor: work equations with and without clearance, efficiencies, multistaging with intercooling, and free air delivered.

## Classification of compressors

Compressors raise the pressure of a gas. They are classified by:

- **Working principle:** reciprocating (positive displacement) and rotodynamic (centrifugal, axial).
- **Pressure rise:** fans (low), blowers (medium), compressors (high).
- **Flow:** intermittent (reciprocating) versus continuous (rotodynamic).
- Selection depends on discharge, pressure ratio, gas properties and duty cycle.

## Reciprocating compressor: single stage, work without clearance

Ideal work for polytropic compression from \(p_1\) to \(p_2\):

\[ W = \frac{n}{n-1}\,p_1V_1\left[\left(\frac{p_2}{p_1}\right)^{\frac{n-1}{n}} - 1\right]. \]

- Isothermal compression (\(n=1\)) does the least work: \(W = p_1V_1\ln(p_2/p_1)\).
- Isentropic compression (\(n=\gamma\)) does the most work.
- The actual cycle lies between, depending on cooling.
- Work per cycle for a single acting cylinder with stroke volume \(V_s\).

Example: compressing 1 m³ of air from 1 bar to 4 bar isothermally needs \(p_1V_1\ln4 \approx 138\) kJ; isentropically (\(\gamma=1.4\)) it needs about 175 kJ.

**Exam tip:** State which compression law you assume; most numerical problems specify polytropic \(n\) or ask for isothermal/isentropic comparison.

## Work with clearance volume

With clearance volume \(V_c\), the indicator diagram includes the expansion of the residual gas from \(V_c\) back to \(V_1'\) before suction begins.

\[ W = \frac{n}{n-1}\,p_1(V_1 - V_4)\left[\left(\frac{p_2}{p_1}\right)^{\frac{n-1}{n}} - 1\right], \]

where \(V_1-V_4\) is the effective swept volume.

- Clearance reduces the volume delivered per cycle.
- Volumetric efficiency \(\eta_v = \frac{V_1 - V_4}{V_s} = 1 + C - C\left(\frac{p_2}{p_1}\right)^{1/n}\), with clearance ratio \(C = V_c/V_s\).
- As pressure ratio rises, \(\eta_v\) falls; a high enough ratio makes delivery zero.

## Efficiencies

- **Volumetric efficiency:** actual versus swept volume.
- **Isothermal efficiency:** isothermal work divided by indicated work, \(\eta_{iso} = W_{iso}/W_{ind}\).
- **Mechanical efficiency:** indicated work versus shaft work.
- **Overall efficiency:** product of the above.

## Multistage compressor and intercooler

For high pressure ratios, compress in stages with intercooling between them.

- **Ideal intercooling** (back to the inlet temperature) reduces work and allows equal pressure ratios per stage.
- For \(z\) stages and overall pressure ratio \(P\), optimum intermediate pressures satisfy \(p_1 p_3 = p_2^2\) per pair, or equal ratios \(r = P^{1/z}\).
- The total work is minimized when the pressure ratios are equal (perfect intercooling).
- The volumetric efficiency stays acceptable because each stage has a modest ratio.

Example: two stages from 1 bar to 16 bar: optimum intermediate pressure \(p_i = \sqrt{1\cdot16} = 4\) bar.

**Exam tip:** Equal pressure ratios is the standard condition for minimum work with perfect intercooling; state it before deriving intermediate pressures.

## Free air delivered (FAD)

FAD is the volume of air at standard inlet conditions (usually 1.013 bar, 15 °C) actually delivered per unit time. It accounts for the reduced density at inlet conditions, and is the true measure of a compressor's capacity, used for rating and testing.

## Quick self-check

1. **Which compression law requires the least work?** Isothermal compression.
2. **How does clearance affect volumetric efficiency?** It lowers it, more so at higher pressure ratios.
3. **What is the optimum pressure ratio per stage?** The overall pressure ratio raised to \(1/z\), with perfect intercooling.
