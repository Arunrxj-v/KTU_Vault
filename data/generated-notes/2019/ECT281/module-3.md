# Electronic Circuits (ECT281) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Field-effect transistors are voltage-controlled devices with very high input resistance. This module covers JFET and MOSFET behaviour, biasing, and the basic amplifier configurations.

## JFET and MOSFET
- **JFET:** a reverse-biased gate-channel junction controls the channel between source and drain; I_DSS and pinch-off voltage V_P are the key parameters.
- **MOSFET:** a gate oxide isolates the gate; there are enhancement and depletion types, n- or p-channel.

Transfer characteristic (square law) for the JFET in saturation: I_D = I_DSS(1 - V_GS/V_P)².

Regions: cutoff, ohmic (triode), and saturation (used for amplification).

## Biasing
- **Self-bias:** source resistor with the gate at ground; V_GS = -I_D R_S, solved together with the transfer curve.
- **Voltage-divider bias:** a divider sets V_G; V_GS = V_G - I_D R_S.
- **Current-source bias:** a stable operating point common in integrated circuits.

Load line: V_DS = V_DD - I_D(R_D + R_S).

## Small-signal model
Transconductance: g_m = dI_D/dV_GS = (2 I_DSS/|V_P|)(1 - V_GS/V_P) = (2/|V_P|)√(I_D I_DSS). Output resistance r_d = 1/y_os.

- **Common source:** A_v ≈ -g_m(R_D || r_d) with the source bypassed; the FET analogue of the CE amplifier.
- **Common drain (source follower):** gain ≈ 1, high input impedance, low output impedance.
- **Common gate:** low input impedance, non-inverting gain.

## Comparison with the BJT
- FET: voltage-controlled, very high input resistance, no thermal runaway, lower transconductance.
- BJT: current-controlled, higher gain-bandwidth, but with bias-current and offset issues.
- Both share the same three-configuration amplifier structure.

## MOSFET amplifier notes
- Enhancement MOSFETs need V_GS above the threshold V_t; I_D = k(V_GS - V_t)² in saturation.
- The body effect shifts V_t when the source is not at body potential.
- Current-mirror biasing is standard in ICs: the operating point is set by device-size ratios rather than resistors.
- MOSFET amplifiers dominate analog ICs: common source for gain, source follower for buffering, common gate for low input impedance.

## Quick self-check
1. What is the key JFET parameter pair? - I_DSS and pinch-off voltage V_P.
2. Which FET configuration is a buffer? - Common drain (source follower).
3. Why do FETs have high input resistance? - The gate is reverse-biased or insulated, so it draws almost no current.
