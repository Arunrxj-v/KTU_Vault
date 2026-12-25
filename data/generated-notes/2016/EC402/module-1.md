# Nanoelectronics (EC402) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module reviews the MOSFET as the baseline device of nanoelectronics and then examines what happens when its dimensions shrink below 100 nm. It treats scaling limits, the family of short-channel effects, and high-K gate dielectrics as the main issues that decide whether the transistor remains viable.

## MOSFET review
The MOSFET is a four-terminal device (gate, source, drain, body) whose channel conductance is controlled by the gate voltage. In strong inversion the threshold voltage is

V_T = V_FB + 2φ_F + Q_dep/C_ox

where V_FB is the flat-band voltage, φ_F the Fermi potential, Q_dep the depletion charge per unit area and C_ox the oxide capacitance per unit area. Above threshold the long-channel saturation current is

I_D = (μ_n C_ox/2)(W/L)(V_GS − V_T)²

Key points:
- The band diagram explains accumulation, depletion and inversion; threshold is the onset of strong inversion.
- Transconductance g_m, output conductance g_ds, on-resistance, subthreshold swing and cut-off frequency summarise performance.
- Channel length L, width W, oxide thickness t_ox and doping N_A are the primary design parameters.

**Exam tip:** Be ready to sketch the band diagram across gate-oxide-semiconductor and mark V_T on the C–V curve.

## Challenges at sub-100 nm
As channel length falls, technological and physical limits appear:
- Lithography, dopant placement and thin-oxide growth become increasingly difficult (technological limits).
- Quantum tunnelling, power density and dopant fluctuation cannot simply be scaled away (physical limits).
- Characteristic lengths - oxide thickness, depletion width, and the natural length λ that describes how the drain field penetrates the channel - determine whether the gate still controls the channel.

## Scaling and short-channel effects
Short-channel effects (SCEs) degrade ideal MOSFET behaviour when L becomes comparable to the depletion widths:
- **Threshold-voltage roll-off:** V_T falls with shorter L because of charge sharing between the gate and the source/drain.
- **DIBL (drain-induced barrier lowering):** the drain voltage lowers the source barrier, so V_T depends on V_D.
- **Subthreshold current:** leakage below V_T; the subthreshold swing is S = (kT/q) ln10 (1 + C_dep/C_ox), ideally 60 mV/decade at room temperature.
- **Velocity saturation:** carriers reach v_sat, so I_D is roughly linear in (V_GS − V_T) instead of quadratic.
- **Channel-length modulation (CLM):** the effective channel shortens as V_DS rises, increasing output conductance.
- **Hot-electron effects:** high-field carriers inject into the oxide, causing damage and threshold shifts.
- **Gate-oxide tunnelling:** direct tunnelling through thin SiO_2 gives exponential gate leakage.
- **Power density:** constant-field scaling fails to keep power under control as device count rises.

**Exam tip:** Separate SCEs caused by drain-field penetration (DIBL, roll-off) from those caused by the high lateral field (velocity saturation, hot carriers).

## High-K gate dielectrics
Replacing SiO_2 with a material of higher permittivity κ lets a thicker physical film give the same capacitance, cutting tunnelling leakage. The equivalent oxide thickness is

EOT = t_high-K (κ_SiO2/κ_high-K) + t_interfacial

Key points:
- EOT is the SiO_2 thickness that would give the same gate capacitance.
- High-K films reduce gate leakage but bring interface traps, mobility loss (remote phonon scattering) and incompatibility with polysilicon gates (Fermi-level pinning), which motivates metal gates.
- HfO_2 and ZrO_2 are typical high-K materials.

## Quick self-check
1. Write the threshold voltage expression. - V_T = V_FB + 2φ_F + Q_dep/C_ox.
2. What causes DIBL? - Drain-field lowering of the source-channel barrier in short channels.
3. What is EOT? - The SiO_2 thickness giving the same capacitance as the high-K stack.
