# Analog And Digital Electronics (MRT203) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module deals with the output stage of analog systems: the MOSFET as a switching and amplifying device, and the power-amplifier classes that deliver signal power to a load. It contrasts the linear devices used for small signals with the efficiency-focused circuits used for driving speakers and actuators.

## MOSFET operating regions
**Past KTU question:** Explain the three regions of operation of MOSFET.

An n-channel enhancement MOSFET conducts when V_GS > V_th. Its output characteristic (I_D vs V_DS) has three regions:
- **Cut-off:** V_GS < V_th, the channel is absent, I_D ≈ 0 - used as an off switch.
- **Linear/triode (ohmic):** V_DS < V_GS − V_th, the channel is continuous; I_D rises with V_DS and the device behaves as a voltage-controlled resistor - used as an on switch.
- **Saturation (active):** V_DS ≥ V_GS − V_th, the channel is pinched off at the drain; I_D is controlled mainly by V_GS: **I_D = ½k_n(V_GS − V_th)²** - used for amplification.

The boundary is V_DS(sat) = V_GS − V_th. For a p-channel device polarities reverse. Key parameters: transconductance g_m, threshold voltage, and channel-length modulation (λ) which causes slight slope in saturation.

## Depletion MOSFET
**Past KTU question:** Explain the construction, working and characteristics of depletion MOSFET.

**Past KTU question:** Describe the construction and explain the operation of depletion mode MOSFET. Also draw the static characteristics.

- **Construction:** a lightly doped substrate (p-type for n-channel) with two heavily doped n+ regions (source and drain); a thin SiO₂ layer separates the gate from the channel. A channel is physically diffused between source and drain, so it exists even at V_GS = 0.
- **Working:** for n-channel, negative V_GS depletes electrons from the channel and reduces I_D (depletion mode); positive V_GS enhances it (enhancement mode). Thus it can operate with both polarities of gate voltage.
- **Characteristics:**
  - Transfer characteristic: **I_D = I_DSS(1 − V_GS/V_P)²**, where I_DSS is the drain current at V_GS = 0 and V_P is pinch-off voltage (negative for n-channel depletion).
  - Output characteristics: same three regions (ohmic, saturation, breakdown), with curves for each V_GS.
- **Applications:** constant-current sources, RF amplifiers, analog switches.
- Comparison: enhancement MOSFET is normally OFF; depletion MOSFET is normally ON at V_GS = 0.

## Power amplifiers: Class A and Class B
**Past KTU question:** Compare Class A with Class B amplifiers.

- **Class A:** the active device conducts for the full 360° of the input cycle; bias point in the middle of the load line.
  - Low distortion (linear), but **maximum theoretical efficiency 25%** (50% for transformer-coupled), and large quiescent dissipation.
  - Used for small-signal stages and low-distortion audio.
- **Class B:** the device conducts for half the cycle (180°); complementary pair (push-pull) handles the other half.
  - **Maximum efficiency 78.5%**, but crossover distortion at the zero crossing; small quiescent current.
  - Used for audio output stages, with Class AB as the practical compromise (slightly biased, low distortion, efficiency near Class B).
- Efficiency η = P_out(ac)/P_dc(supply); power dissipation and heatsinking are central design issues.

**Exam tip:** A comparison table (conduction angle, efficiency, distortion, bias, applications) earns marks quickly; add the push-pull circuit sketch for Class B.

## Quick self-check
1. **What is the condition for MOSFET saturation?** - V_DS ≥ V_GS − V_th.
2. **Why is a depletion MOSFET "normally ON"?** - A channel is built in, so current flows at V_GS = 0.
3. **Which class has higher efficiency, A or B?** - Class B (up to 78.5%) versus Class A (25-50%).
