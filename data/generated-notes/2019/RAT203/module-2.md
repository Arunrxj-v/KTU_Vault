# Electronic Devices And Circuits (RAT203) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module treats bipolar junction transistor biasing and small-signal amplification. It covers the operating point, stability factors, the common-emitter amplifier, low-frequency models, and multistage coupling.

## Need for biasing and the operating point
Biasing establishes a quiescent collector current and collector-emitter voltage so the transistor stays in the active region over the whole signal swing.

- Operating point Q = (I_CQ, V_CEQ).
- The DC load line joins V_CE = V_CC (cut-off) and I_C = V_CC/R_C (saturation).
- Factors affecting Q: temperature (I_CBO, V_BE, β), transistor replacement, and supply variation.
- Stability factor S = ∂I_C / ∂I_CBO, with lower S meaning better stability.

**Past KTU question:** Define the operating point and identify the factors affecting its stability; derive the general expression for the stability factor; determine the operating point and stability factor for a fixed-bias circuit with β = 50, V_CC = 6 V, R_C = 2 kΩ, R_B = 530 kΩ, V_BE = 0.7 V.

**Exam tip:** Fixed bias: I_B = (V_CC - V_BE)/R_B = 10 µA, I_C = βI_B = 0.5 mA, V_CE = 6 - 0.5·2 = 5 V, S = 1 + β = 51 (the worst case).

## Biasing circuits
- Fixed bias (base resistor): simple, but S = 1 + β is poor.
- Collector-to-base bias: negative feedback improves stability.
- Voltage-divider (self) bias: R1 and R2 set V_B; an emitter resistor gives the most stable Q, with S depending on the ratio R_B/R_E.
- Emitter bias: a negative supply with an emitter resistor.

**Past KTU question:** With a neat circuit diagram and relevant equations explain voltage-divider bias for a common-emitter configuration.

**Exam tip:** For voltage-divider bias, V_B ≈ V_CC R2/(R1 + R2), I_E = (V_B - V_BE)/R_E, and I_C ≈ I_E.

## Common-emitter amplifier
The CE amplifier is the most widely used configuration: the emitter is common to input and output.

- Voltage gain A_v = -h_fe R_L' / h_ie (or -g_m (R_C ∥ R_L)), negative sign meaning phase inversion.
- Input resistance R_i = R_B ∥ h_ie; output resistance R_o ≈ R_C.
- Coupling capacitors C_in and C_out block DC while passing AC; the bypass capacitor C_E across R_E increases AC gain while maintaining DC bias.
- At low frequency, coupling and bypass capacitors set the lower cut-off.

**Past KTU question:** With a neat diagram explain the working of a CE amplifier and the role of coupling and bypass capacitors.

**Exam tip:** The bypass capacitor removes AC negative feedback from R_E, so the gain rises from ≈ -R_C/(R_E + r_e) to ≈ -R_C/r_e.

## Low-frequency BJT models
- Hybrid model: h_ie, h_re, h_fe, h_oe - a two-port representation with units Ω, dimensionless, dimensionless, Siemens.
- Hybrid-pi (π): r_π, g_m, C_π, C_μ, r_o; g_m = I_C/V_T, r_π = β r_e.
- Miller effect: the feedback capacitance C_μ appears at the input multiplied by (1 + A_v), lowering the high-frequency cut-off: C_M = C_μ (1 + |A_v|).

**Past KTU question:** Draw the low-frequency equivalent circuit of a BJT; draw the hybrid-pi model and list the parameters; briefly explain Miller effect capacitance.

**Exam tip:** Miller effect explains why a small feedback capacitance dominates high-frequency response in inverting amplifiers.

## Multistage amplifiers and coupling
- RC coupling: cheap and compact, but lossy at low frequencies.
- Transformer coupling: good impedance matching, but bulky and limited bandwidth. A transformer-coupled power amplifier uses the winding resistance as the load, so the DC collector current is not dissipated in the winding; it gives higher efficiency and no DC in the load, at the cost of core loss and a poor low-frequency response.
- Direct coupling: no low-frequency limit, but DC drift.
- Overall gain is the product of stage gains; decibel gain A_dB = 20 log A_v.

**Past KTU question:** Briefly explain the three types of coupling methods used in multistage amplifiers.

**Exam tip:** In RC-coupled stages, each stage loads the previous one, so the overall gain is lower than the product of the unloaded gains.

## Quick self-check
1. What is the stability factor of fixed bias? - S = 1 + β.
2. Why is a bypass capacitor used at the emitter? - It shorts the emitter resistor for AC, increasing gain while keeping DC bias.
3. What is the Miller capacitance at the input? - C_M = C_μ(1 + |A_v|).
