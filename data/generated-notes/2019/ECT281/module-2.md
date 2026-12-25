# Electronic Circuits (ECT281) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
The bipolar junction transistor is a current-controlled device at the heart of small-signal amplifiers. This module covers its operation, biasing, and the three basic amplifier configurations.

## BJT structure and operation
Two junctions: emitter-base (forward biased) and collector-base (reverse biased) in the active region.

- Currents: I_E = I_B + I_C; I_C = β I_B = α I_E.
- Regions: cutoff (both off), active (amplifier), saturation (both on).
- Transconductance: g_m = I_C/V_T.

## Biasing
The operating point Q must be stable against temperature and β variation.

- **Fixed bias:** I_B = (V_CC - V_BE)/R_B; simple but β-dependent.
- **Collector feedback:** base resistor returned to the collector; improves stability.
- **Voltage-divider bias:** most common; V_B ≈ V_CC R2/(R1+R2), I_E ≈ V_B/R_E; stable when the divider is stiff.
- **Emitter bias:** dual supply with a large emitter resistor.

Load line: from V_CE = V_CC - I_C(R_C + R_E), plotted on the output characteristics; Q lies on this line.

**Exam tip:** Compute I_CQ and V_CEQ, check the active region, and discuss stability for each bias circuit.

## Small-signal model
The hybrid (h-parameter) model: v_be = h_ie i_b + h_re v_ce; i_c = h_fe i_b + h_oe v_ce.

Typical values: h_ie ≈ 1-2 kΩ, h_fe ≈ 100, h_oe ≈ 25 μS.

## CE, CB, and CC amplifiers
- **Common emitter:** large voltage gain (≈ -h_fe R_L/h_ie), phase inversion, moderate input/output resistance; the workhorse amplifier.
- **Common base:** current gain < 1, large voltage gain, low input resistance; good high-frequency response.
- **Common collector (emitter follower):** voltage gain ≈ 1, high input resistance, low output resistance; a buffer.

## Frequency response
Coupling and bypass capacitors set low-frequency cutoffs; junction and Miller capacitances set the high-frequency cutoff. Mid-band gain is flat, and the gain-bandwidth product is roughly constant. The transistor f_T limits high-frequency use.

## Coupling and distortion
- Coupling capacitors block DC between stages and set the low-frequency cutoff; bypass capacitors keep the emitter at AC ground.
- Thermal runaway: rising temperature raises I_C, which raises dissipation; emitter degeneration and stable bias prevent it.
- Distortion: non-linear operation near saturation or cutoff clips the waveform; negative feedback reduces it.
- Maximum symmetrical swing is limited by the load line and the bias point.

## Quick self-check
1. Which configuration is the emitter follower? - Common collector.
2. What makes voltage-divider bias stable? - A stiff divider and emitter degeneration reduce sensitivity to β.
3. Which configuration inverts the signal? - Common emitter.
