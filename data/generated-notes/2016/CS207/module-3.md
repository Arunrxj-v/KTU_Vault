# ELECTRONIC DEVICES & CIRCUITS (CS207) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module is about transistor amplifiers. It explains biasing and the operating point, the DC load line, thermal stability, and voltage-divider bias, then analyses the RC coupled amplifier (voltage gain, frequency response) and the effects of cascading stages on gain and bandwidth.

## Transistor Biasing and the Operating Point
Biasing sets a transistor's DC collector current and collector-emitter voltage so that it stays in the active region. The operating point (Q-point) = (ICQ, VCEQ) determines where the signal swings; too close to saturation or cut-off causes clipping. Good bias should be independent of temperature and of transistor-to-transistor β variations. Common bias circuits include fixed bias, collector feedback, emitter bias and voltage-divider bias.

## DC Load Line
For a common-emitter circuit, Kirchhoff's voltage law gives VCC = IC·RC + VCE (neglecting RE or including it). Plotting this equation on the IC-VCE plane gives a straight line from (VCC, 0) to (0, VCC/RC) - the DC load line. The Q-point lies on this line; the AC load line uses the effective AC resistance and usually has a steeper slope. Maximum symmetrical swing is limited by the nearest cut-off or saturation point.

## Thermal Stability
IC increases with temperature because leakage current ICO, base-emitter voltage (|VBE| decreases), and β all change. This can shift the Q-point and lead to thermal runaway. Stability factor S = dIC/dICO measures sensitivity; lower S is better. Emitter degeneration (RE) provides negative feedback: a rise in IC increases VE and reduces VBE, counteracting the change. Voltage-divider bias with RE gives good stability.

## Voltage Divider Bias
Two resistors R1, R2 from VCC set the base voltage: VB ≈ VCC·R2/(R1+R2), valid when the divider current is much larger than the base current. Then VE = VB − VBE, IE = VE/RE, IC ≈ IE, and VCE = VCC − IC(RC + RE). It stabilises the Q-point against β and temperature changes and is the standard discrete-amplifier bias.

## RC Coupled Amplifier: Voltage Gain
Stages are coupled through capacitors that block DC and pass AC. In the mid-band, the small-signal voltage gain is Av ≈ −β·(RC || RL)/rbe, or in hybrid-π terms Av = −gm(RC || RL), with input resistance ≈ R1 || R2 || rπ and output resistance ≈ RC. The negative sign shows phase inversion. Gain is highest at mid frequencies.

## Frequency Response of RC Coupled Amplifier
Gain is not constant with frequency. Coupling and bypass capacitors cause a low-frequency roll-off (high-pass effect), while transistor and stray capacitances cause a high-frequency roll-off (low-pass effect). The bandwidth is the range between the −3 dB points, with gain-bandwidth trade-offs. Mid-band gain, lower cutoff fL, upper cutoff fH, and the gain-bandwidth product are key specifications.

## Multistage Amplifiers: Cascading Effect on Gain and Bandwidth
Cascading amplifiers multiplies voltage gains (in dB, adds them): overall Av = Av1·Av2·... However, the overall bandwidth shrinks: if each stage has bandwidth BW, an n-stage cascade has roughly BW·√(2^(1/n) − 1), which is less than BW (e.g. two identical stages give ≈0.64·BW). Gain and bandwidth thus trade off, a manifestation of the gain-bandwidth constraint.

## Quick self-check
1. What is the Q-point? The quiescent (DC) operating values of collector current and collector-emitter voltage, ICQ and VCEQ.
2. Why does emitter resistance improve stability? It provides negative feedback: an IC increase raises VE and lowers VBE, reducing IC.
3. What happens to bandwidth when two identical stages are cascaded? It decreases to about 0.64 of a single stage's bandwidth.

