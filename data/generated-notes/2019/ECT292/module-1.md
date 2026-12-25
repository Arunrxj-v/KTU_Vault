# Nanoelectronics (ECT292) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module reviews MOSFET physics and then examines what happens when devices shrink below 100 nm: technological and physical limits, short-channel effects, and the use of high-K gate dielectrics to keep gate control while scaling oxide thickness.

## MOSFET review
The MOSFET has a gate (metal/poly over an insulator), source and drain, and a body. The band diagram shows the flat-band condition, accumulation, depletion, and inversion.

- Threshold voltage: V_T = V_FB + 2φ_F + (√(2qε_si N_A (2φ_F)))/C_ox, where V_FB is the flat-band voltage, φ_F the Fermi potential, and C_ox = ε_ox/t_ox.
- Above V_T, drain current in saturation follows the square law I_D = ½ μ_n C_ox (W/L)(V_GS − V_T)² (long channel).
- Key parameters: μ_n, C_ox, W/L, V_T, λ (channel-length modulation), and the body effect.

**Exam tip:** Reducing t_ox increases C_ox and drive current but also increases gate leakage and field stress.

## Challenges at sub-100 nm
Technological limits: lithography resolution, dopant fluctuation, oxide thickness (a few atomic layers), and power density. Physical limits: velocity saturation, quantum tunnelling, and the discrete nature of charge.

**Characteristic length λ** measures how far a drain potential penetrates into the channel; a shorter channel relative to λ means poorer gate control.

## Scaling and short-channel effects
- Channel-length modulation: the effective channel shortens with V_DS, raising output conductance.
- Oxide thickness scaling: thinner oxide gives better control but direct tunnelling (leakage).
- Threshold voltage scaling: V_T falls with channel length (V_T roll-off) and with drain voltage (DIBL).
- Non-uniform dopant concentration: makes V_T sensitive to local doping.
- Hot-electron effects: high field near the drain injects carriers into the oxide, causing degradation.
- Subthreshold current: exponential leakage below V_T, I_D ∝ e^{q(V_GS−V_T)/nkT}, increasing with lower V_T.
- Velocity saturation: at high field, carrier velocity saturates, so drive current becomes linear in (V_GS − V_T) rather than quadratic.
- DIBL (drain-induced barrier lowering): the drain lowers the source barrier, shifting V_T and increasing off-current.
- Power density: dynamic power P = αCV²f plus static leakage, which becomes dominant.

**Exam tip:** DIBL = ΔV_T/ΔV_DS, usually in mV/V. It worsens as channel length shrinks.

## High-K gate dielectrics
Thicker physical films of a high-K material (HfO2, K ≈ 20–25) can give the same capacitance as an ultrathin SiO2 layer, reducing tunnelling leakage.

Effective oxide thickness (EOT) = t_high-k × (ε_SiO2/ε_high-k). A 10 nm HfO2 film with K = 25 gives EOT ≈ 1.6 nm.

Effects on performance: lower gate leakage, similar C_ox if EOT is fixed, but possible issues with interface quality, threshold voltage shifts (Fermi-level pinning), and reduced mobility due to remote phonon scattering.

**Exam tip:** Be ready to compute EOT and compare gate leakage for SiO2 versus a high-K stack.

## Quick self-check
1. Write the EOT formula. EOT = t_ox(ε_SiO2/ε_ox).
2. What causes DIBL? Drain-induced reduction of the source barrier in short channels.
3. Why does velocity saturation change the I–V law? At high field the carrier velocity stops increasing with field, making I_D ∝ (V_GS − V_T).
