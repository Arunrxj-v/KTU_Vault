# POWER ELECTRONICS AND DRIVES (MR404) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module analyses controlled rectifiers (single-phase and three-phase), AC voltage controllers and DC-DC switching regulators, with their waveforms, output-voltage expressions, and design considerations.

## Single-phase controlled rectifiers
- **Fully controlled (full converter)** - four SCRs; with R load, output average voltage Vdc = (Vm/pi)(1 + cos alpha). With RL load, conduction may be continuous or discontinuous.
- **Half-controlled (semi-converter)** - two SCRs and two diodes; output cannot go negative.
- **RLE load** - the load current depends on E and L; continuous conduction gives a smooth current.
- **Rectifier and inverter modes** - for alpha < 90 degrees average power flows to the load (rectifier); for alpha > 90 degrees the converter can return power to the source (inverter mode) with a suitable load emf.

Waveforms show the phase-controlled output pulses; discontinuous conduction occurs when the current reaches zero before the next firing.

Key relations for continuous, ripple-free current:
- Vdc = (2Vm/pi) cos alpha (full converter, single-phase).
- Input line current is quasi-square; real power P = Vdc x Idc.
- Power factor = P/(Vs x Irms); fundamental displacement factor = cos alpha (approximately).
- THD depends on the waveform; phase control introduces harmonics and a poor power factor at large firing angles.

**Source inductance** causes overlap (commutation interval mu) during which two devices conduct; output voltage drops by (2 omega Ls Idc)/pi in the single-phase full converter, and commutation notches appear on the supply.

## Three-phase controlled rectifiers
- **Fully controlled bridge** - six SCRs; with continuous conduction, ripple-free current: Vdc = (3 Vm / pi) cos alpha, where Vm is peak phase voltage (line-to-neutral), i.e. Vdc = 1.35 Vl cos alpha with Vl the line voltage.
- **Half-controlled bridge** - three SCRs and three diodes; unidirectional output, better power factor at high alpha but cannot invert.

## AC voltage controllers
A pair of SCRs (or triac) controls the RMS voltage applied to the load by phase control. With R load, Vrms = Vm sqrt[(pi - alpha)/2pi + sin 2alpha / 4pi]. For RL loads, extinction angle exceeds pi; the control range is limited. Applications: lamp dimming, fan speed, heater control, soft starting of induction motors.

## DC-DC switching regulators
- **Buck** - Vo = D Vin (step down); inductor current continuous; output ripple depends on L, C, f.
- **Boost** - Vo = Vin/(1 - D) (step up).
- **Buck-boost** - Vo = -Vin D/(1 - D).

For continuous conduction, the inductor-current rise equals the fall over a period. Non-idealities (capacitor ESR, inductor resistance) increase ripple and loss; qualitative treatment suffices. Design of filter inductance uses the allowed current ripple delta I = (Vin - Vo)D/(f L); filter capacitance uses the allowed voltage ripple. Power devices are selected by voltage stress (Vin for buck, Vo for boost), peak current, and switching frequency.

**Exam tip:** Write the dc output expressions and always state the assumptions - continuous conduction and ripple-free load current.

## Quick self-check
1. What happens to a fully controlled rectifier for alpha > 90 degrees? - Average output voltage becomes negative; it can operate as an inverter if the load can supply power.
2. Derive the buck converter voltage ratio. - Volt-second balance: (Vin - Vo)DT = Vo(1 - D)T, giving Vo = D Vin.
3. Why do AC voltage controllers with RL loads have limited range? - Inductance delays current extinction, so the control range of alpha is restricted and the load voltage does not reach zero.
