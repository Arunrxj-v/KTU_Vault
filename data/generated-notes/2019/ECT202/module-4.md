# ANALOG CIRCUITS (ECT202) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers large-signal audio power amplifiers - classes A, B, AB, C and D - with their efficiency and distortion characteristics, and linear voltage regulators, both series and shunt, with regulation figures and protection schemes.

## Classification of power amplifiers
Power amplifiers deliver large signals to a load; their class defines the conduction angle of the active device:
- **Class A:** conducts for the full 360 degrees - low distortion, low efficiency (maximum 25% with resistive load, 50% with transformer coupling).
- **Class B:** conducts for 180 degrees - higher efficiency (78.5% theoretical), but crossover distortion.
- **Class AB:** conducts slightly more than 180 degrees - a compromise reducing crossover distortion with efficiency close to class B.
- **Class C:** conducts much less than 180 degrees - high efficiency (up to ~80%+), used in RF, severe distortion.
- **Class D:** switching amplifier - devices are either fully on or off, efficiency > 90%, uses pulse-width modulation and a lowpass filter.

## Transformer-coupled class A and push-pull class B/AB
- **Transformer-coupled class A:** the AC swing can exceed the supply, so the theoretical maximum efficiency is 50%; the transformer also matches the load. Demerit: core saturation and poor low-frequency response.
- **Push-pull class B:** two complementary (or transformer-coupled) devices conduct on alternate half-cycles; output is the sum. Theoretical efficiency pi/4 = 78.5%.
- **Crossover distortion** arises from the base-emitter dead band around zero crossing in class B; class AB biases the devices slightly on to eliminate it.
- **Push-pull class AB:** bias with diodes or V_BE multiplier; the standard audio output stage.

## Complementary-symmetry and class C/D amplifiers
- **Complementary symmetry:** NPN and PNP (or N/P MOSFET) emitter followers drive the load directly without a transformer; needs a split supply.
- **Class C:** biased well beyond cutoff, current flows in short pulses that excite an LC tank - high efficiency for RF.
- **Class D:** PWM input drives switching devices; an LC filter recovers the audio - high efficiency because devices dissipate only during transitions.
- **Efficiency and distortion:** class A < AB < B < C < D in efficiency; distortion generally the reverse, though class D adds switching distortion.

## Linear voltage regulators: series and shunt
A voltage regulator holds the output constant against line and load variations.
- **Series regulator:** a pass transistor in series with the load, with error amplifier and reference; control element varies its V_CE to absorb the difference - high efficiency, low output impedance.
- **Shunt regulator:** a transistor in parallel with the load shunts excess current; simple, but wastes current - lower efficiency.
- **Working:** the reference voltage is compared with a fraction of the output (feedback divider); the error drives the pass transistor to hold V_o ~ V_ref (1 + R1/R2) for the series configuration.
- Short-circuit protection limits the pass transistor current; fold-back protection reduces both output voltage and current further under overload, reducing the pass transistor dissipation.

## Load and line regulation
- **Line regulation:** change in output voltage per unit change in input voltage, at constant load - Delta V_o/Delta V_in, ideally zero, typically mV/V or a percentage.
- **Load regulation:** change in output voltage per unit change in load current (or from no-load to full-load) - Delta V_o/Delta I_L; a good regulator has very low output impedance.
- Example: output falls from 10.00 V at no load to 9.95 V at 1 A -> load regulation = 50 mV/A (or 0.5%).
- **Ripple rejection** describes the suppression of input ripple.
**Exam tip:** Write the definitions with units and one example each - this is a frequent two-mark question.

## Quick self-check
1. What are the theoretical maximum efficiencies of class A (transformer-coupled) and class B? - 50% and 78.5%.
2. What causes crossover distortion and how is it removed? - The dead band at zero crossing; class AB bias removes it.
3. Define load regulation. - The change in output voltage per unit change in load current (or from no-load to full-load).

