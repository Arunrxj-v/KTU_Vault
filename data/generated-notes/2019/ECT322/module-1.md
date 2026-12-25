# POWER ELECTRONICS (ECT322) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module surveys the semiconductor devices at the heart of power conversion - diodes, BJTs, MOSFETs, IGBTs, SCRs and GTOs - and examines their static and dynamic characteristics. It then covers the protection and driving circuits (drivers and snubbers) needed to use them safely, and finishes with single- and three-phase diode and controlled rectifiers.

## Overview of Power Electronics Applications
Power electronics converts electrical energy between forms - AC to DC (rectifier), DC to DC (chopper), DC to AC (inverter), AC to AC (cycloconverter, AC regulator) - using semiconductor switches. Applications include motor drives, switched-mode power supplies, HVDC, UPS, renewable-energy interfaces, induction heating and electric vehicles.

Key ideas: switches operate fully on or fully off to keep losses low, and controlling the on/off duty cycle shapes the output.

## Power Diodes - Static and Dynamic Characteristics
- A pn junction with a large area for current handling. In forward bias it conducts after the threshold voltage (about 0.7 V for Si); in reverse it blocks up to the breakdown voltage.
- **Static:** the forward V-I curve, reverse leakage and avalanche breakdown.
- **Dynamic: reverse recovery.** The stored charge Qrr must be removed before the device can block, causing a reverse current spike and turn-off loss. Fast-recovery and Schottky diodes reduce it. The recovery time is trr = ts + tf.
- Types: pin diode, Schottky (fast, low forward drop), fast-recovery.

**Exam tip:** Sketch the reverse recovery waveform and label Qrr and trr - a standard question.

## Bipolar Power Transistor (BJT)
- A three-terminal current-controlled device: base current controls collector current. NPN power transistors are common.
- **Static characteristics:** output characteristics IC vs VCE for various IB; quasi-saturation matters at high current; the safe operating area (SOA) limits use.
- **Dynamic behaviour:** a storage-time turn-off delay due to excess minority carriers, plus secondary-breakdown risk and current hogging.
- Advantages: low conduction drop. Drawbacks: continuous drive power, slow turn-off, second breakdown.

## Power MOSFET
- A voltage-controlled, majority-carrier device - very fast switching with no storage time.
- The on-state resistance RDS(on) rises with temperature (which helps current sharing); its output characteristics show linear and saturation regions.
- **Dynamic:** gate charge drives turn-on and turn-off; input capacitance Ciss = Cgs + Cgd (Miller effect); body diode present.
- Losses: conduction = I²RDS(on); switching = ½ V I (ton + toff) f.
- Best at high frequency and lower voltage.

**Exam tip:** Compare the MOSFET (voltage-driven, fast, higher conduction loss at high voltage) with the BJT (current-driven, slower, low drop).

## IGBT
- A hybrid: MOS gate with a bipolar collector - the easy drive of a MOSFET with the low on-state drop of a BJT.
- Modern conduction-modulated (trench/LPT) designs dominate; turn-off has a tail current, so turn-off losses exceed a MOSFET's, but it suits medium-frequency, high-power use.
- Static characteristic: IC vs VCE. It cannot conduct reverse current and needs an antiparallel diode.

## SCR and GTO
- **SCR (thyristor):** a four-layer pnpn latching device. It turns on by a gate pulse, by breakover or by excessive dv/dt; once latched the gate loses control, and it turns off only when anode current falls below the holding current or by forced commutation. Key data: latching and holding currents, turn-on (spreading) and turn-off times, dv/dt and di/dt ratings.
- **GTO (gate turn-off thyristor):** can be turned off by a negative gate pulse, at the cost of a large negative gate current (turn-off gain of only a few); used in very high power.

## Protection Circuits and Driver Circuits
- **Overcurrent protection:** fuses, fast circuit breakers, electronic sensing with shutdown.
- **Overvoltage clamping:** varistors, TVS diodes, snubbers.
- **Snubber circuits:** R-C across the switch to limit dv/dt and absorb turn-off energy; R-C-D to reduce turn-on loss; R-L-C for damping ringing. A turn-off snubber slows the voltage rise so the current falls first, moving the loss out of the device.
- **BJT driver:** a base-current pulse with overdrive for fast turn-on and negative base current for turn-off.
- **MOSFET/IGBT driver:** a gate-charge source (typically +10 to +15 V on, 0 or −5 V off), isolated gate drive and a gate resistor controlling dv/dt. Miller clamping, desaturation detection and bootstrap supplies are common features.

## Single-Phase and Three-Phase Diode Bridge Rectifiers
- Single-phase full-wave bridge: Vdc = 2Vm/π, with a ripple factor of about 48 %; a capacitor filter reduces the ripple further.
- Three-phase bridge: six diodes, Vdc = 3√3 Vm/π, with a ripple frequency six times the line frequency and a much smaller ripple factor than the single-phase case.

## Single-Phase and Three-Phase Controlled Rectifiers
Replace diodes by SCRs to control the output:
- Single-phase full converter: Vdc = (2Vm/π) cos α, where α is the firing angle; for α > 90° it can invert.
- Three-phase full converter: Vdc = (3√3 Vm/π) cos α.
- Half-wave and semi-converter variants behave differently (the semi-converter output is always positive).

**Exam tip:** These formulas are asked most often - remember the maximum average value and the cos α factor.

## Quick self-check
1. *What causes reverse recovery in a diode?* - Stored minority charge that must be swept out before the junction can block.
2. *Why is the MOSFET preferred at high frequency?* - It is a majority-carrier device with no storage time, so it switches much faster.
3. *Average DC output of a single-phase full diode bridge with peak Vm?* - 2Vm/π.
