# POWER ELECTRONICS (ECT322) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
DC-DC converters change one DC level into another by switching and storing energy in inductors and capacitors. This module analyzes the three non-isolated converters - buck, boost and buck-boost - in continuous conduction mode, extends the treatment to isolated topologies (forward, push-pull, half-bridge, full-bridge, flyback), and ends with the switched-mode power supply as a complete system.

## DC-DC Switch-Mode Conversion - Key Relations
The analysis uses inductor volt-second balance (average inductor voltage is zero in steady state) and capacitor charge balance. Define the duty cycle D = Ton/T.

- **Buck:** V0 = D·Vin
- **Boost:** V0 = Vin/(1 − D)
- **Buck-boost:** V0 = −Vin·D/(1 − D)

## Buck Converter (Step-Down)
- Circuit: switch, diode, inductor and capacitor (LC filter).
- Switch on: VL = Vin − V0 and the inductor current rises. Switch off: VL = −V0 and it falls through the diode.
- Volt-second balance: (Vin − V0)D + (−V0)(1 − D) = 0 → **V0 = D·Vin**, with 0 ≤ D ≤ 1.
- Inductor current ripple: ΔIL = V0(1 − D)T/L.
- The average inductor current equals the load current: IL = I0 = V0/R.
- The CCM/DCM boundary is reached when ΔIL/2 = I0.

## Boost Converter (Step-Up)
- Energy stored in the inductor while the switch is on is delivered to the output when it is off.
- Volt-second balance: Vin·D + (Vin − V0)(1 − D) = 0 → **V0 = Vin/(1 − D)**, with D > 0.
- The output is always greater than the input; the input current is continuous while the diode current is pulsed.
- In ideal CCM, I0 = Iin(1 − D).

## Buck-Boost Converter
- Volt-second balance in the inverting arrangement: Vin·D + (−V0)(1 − D) = 0 → **V0 = −Vin·D/(1 − D)**.
- The output magnitude can be lower (D < 0.5) or higher (D > 0.5) than the input, with inverted polarity.
- Both the input and output currents are pulsed.

**Exam tip:** Always start from volt-second balance and sketch the vL waveform - that is where marks are earned. Memorize the three gains: D, 1/(1−D), D/(1−D).

## Continuous Conduction Mode
- The inductor current never reaches zero within a period.
- The condition is I0 > ΔIL/2, which is assumed by the formulas above.
- In DCM the conversion ratio depends on the load as well as on D.
- Why CCM matters: the output depends only on D, so control is simpler, but the converter must handle a higher average inductor current.

## Isolated Converters
Galvanic isolation is required for safety, voltage scaling and multiple outputs, so a transformer replaces the inductor.

- **Forward converter:** energy is transferred while the switch is on, via a transformer with a reset winding; the output is LC-filtered and the gain is V0 = D·Vin·n2/n1. The core must be reset each cycle (tertiary winding or active clamp).
- **Push-pull:** two switches drive a centre-tapped primary alternately; both halves of the B-H loop are used; the gain is roughly 2D·Vin·n.
- **Half-bridge:** two switches with two capacitors splitting the input; the primary sees ±Vin/2.
- **Full-bridge:** four switches, the primary sees ±Vin - the highest power capability, at the cost of four devices to drive.
- **Flyback:** a buck-boost in disguise; the transformer acts as a coupled inductor. Energy is stored while on and delivered while off. Gain V0 = Vin·n·D/(1−D). It is simple and cheap, common for low-power and standby supplies, but with high peak currents and ripple.

**Exam tip:** Remember that the flyback is a buck-boost with isolation and the forward is a buck with isolation.

## Switched Mode Power Supply (SMPS)
An SMPS is a complete regulated DC-DC system built around a converter:

- **Power stage:** converter + transformer + rectifier + filter.
- **Control stage:** PWM comparator, error amplifier with a reference, and a compensation network for closed-loop regulation against line and load changes.
- **Isolated feedback:** optocoupler or signal transformer.
- **Protection:** overcurrent, overvoltage, thermal shutdown, soft start.
- Advantages over linear supplies: much higher efficiency, smaller magnetics at high frequency, wider input range. Disadvantages: EMI, ripple and greater complexity.
- Efficiency η = P0/Pin, and losses = conduction + switching + core + drive.

## Quick self-check
1. *Output of a buck converter with D = 0.4 and Vin = 24 V?* - V0 = 9.6 V.
2. *Why can't a boost converter give V0 ≤ Vin in CCM?* - Because V0 = Vin/(1−D) with 0 ≤ D < 1.
3. *Which isolated converter stores energy in the transformer during the on-time?* - The flyback, which is why it is a buck-boost derivative.
