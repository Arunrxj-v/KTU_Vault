# Analog Electronics(Mc) (EC209) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module treats the BJT and the FET as amplifying devices. It covers biasing and bias stability, the h-parameter small-signal model, frequency response, the cascode configuration and FET characteristics. It closes with thermal runaway, a practical consequence of unstable bias.

## BJT biasing and stability
Definition: Biasing sets a quiescent operating point (Q-point) so the transistor amplifies without clipping.
- Fixed bias is simple but unstable; collector-feedback and voltage-divider bias are more stable.
- The stability factor S = dIC/dICO measures bias sensitivity; lower S is better.
- For voltage-divider bias, S is approximately 1 + Rth/RE in the worst case of beta variation.
**Past KTU question:** Define an expression to obtain the stability factor of BJT.

## Thermal runaway
Definition: A self-reinforcing rise in collector current as temperature increases.
- IC rises with temperature: reverse saturation current roughly doubles every 10 degrees C, and VBE falls about 2 mV per degree.
- Higher IC means higher power dissipation, which raises temperature further.
- Mitigation: an emitter resistor, heat sinks, stable bias and power derating.
**Past KTU question:** Elucidate thermal runaway.

## Small-signal h-parameter model
Definition: A two-port linear model of a BJT around its Q-point.
- Parameters: hie (input impedance), hre (reverse voltage gain), hfe (current gain), hoe (output admittance).
- CE amplifier: Ai = -hfe/(1 + hoe RL); Av = Ai RL / hie; Ri = hie; Ro is approximately 1/hoe.
- The hybrid-pi model is the physical alternative; h-parameters are the measured ones.
**Past KTU question:** Draw h-parameter model of CE amplifier and derive its voltage gain, current gain, input impedance and output impedance.

## Frequency response of amplifiers
Definition: The variation of gain magnitude and phase with input frequency.
- Low-frequency roll-off comes from coupling and bypass capacitors.
- Midband is the flat region where the amplifier behaves ideally.
- High-frequency roll-off comes from internal capacitances (Cpi, Cmu) and the Miller effect.
- Bandwidth = fH - fL; the gain-bandwidth product is roughly constant for a given device.
- Bode plots show -20 dB/decade slopes, with cut-off at the -3 dB points.
**Past KTU question:** With a graph, explain the frequency response of amplifiers.

## Cascode amplifier
Definition: A common-emitter stage driving a common-base stage in series.
- It combines high input impedance (CE) with high output impedance (CB).
- It nearly eliminates the Miller effect because the CB stage holds the CE collector voltage almost constant, giving wide bandwidth.
- Used in RF amplifiers, current mirrors and differential input stages.
**Past KTU question:** Give a note on cascode amplifier.

## MOSFET and FET characteristics
Definition: The MOSFET is a voltage-controlled device in which a gate field modulates a channel between source and drain.
- Construction: substrate, source and drain diffusions, thin gate oxide and a metal or polysilicon gate; enhancement or depletion type; n- or p-channel.
- Threshold voltage Vth; in saturation ID = (1/2) mu Cox (W/L)(VGS - Vth)^2.
- Drain characteristics show ohmic (triode), saturation and cutoff regions; the transfer characteristic plots ID against VGS.
- Very high input impedance makes FETs ideal for buffers and low-noise front ends.
**Past KTU question:** Describe the construction of MOSFET; give a note on drain characteristics of FET.

## Quick self-check
1. What is the Miller effect?
   Answer: The effective multiplication of feedback capacitance Cmu by (1 + |Av|) at the input, which lowers high-frequency gain.
2. Why does the cascode have wider bandwidth than a CE amplifier?
   Answer: The common-base stage shields the input from the collector capacitance, suppressing the Miller effect.
3. What causes thermal runaway?
   Answer: Positive feedback between temperature rise and collector current.
