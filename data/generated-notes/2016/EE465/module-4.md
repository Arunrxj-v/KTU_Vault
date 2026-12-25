# Power Quality (EE465) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Mitigation restores acceptable power quality by filtering harmonics, compensating voltage sags and swells, and correcting power factor, with grounding and wiring practice as the final foundation. This module covers passive and active filters, DVR, DSTATCOM, UPQC, active PFC, and wiring solutions.

## Harmonic elimination and passive filters
Passive filters use L-C networks tuned to a harmonic. A single-tuned shunt filter at harmonic h satisfies **h = 1/(2πf₁√(LC))**, presenting low impedance at that frequency and diverting harmonic current from the source. Design steps: tune slightly below the harmonic (e.g., 4.7 for the 5th), compute L and C for the required reactive compensation and sharpness Q, and check the capacitor voltage rating.

Demerits: fixed tuning, possible resonance with the source (amplifying other orders), large size and cost, dependence on source impedance, and overload from harmonic currents.

## Active filters
Active filters inject a compensating current equal and opposite to the harmonic content using a voltage-source inverter and a current controller.
- **Shunt active filter:** most common - injects harmonic current at the load bus, cancelling distortion.
- **Series active filter:** injects voltage to isolate harmonics between load and source.
- **Hybrid filter:** passive plus active - a lower-rated active part with a passive filter, cost effective.

Advantages: adaptive, multi-order, no fixed resonance. Drawbacks: rating limits, cost and control complexity.

## Sag/swell correction and power quality conditioners
- **DVR (Dynamic Voltage Restorer):** series-connected VSI with an injection transformer; it adds a voltage phasor during a sag or swell to restore the load voltage. It needs energy storage (capacitor/battery) or energy from the line.
- **DSTATCOM (Distribution Static Compensator):** shunt VSI injecting reactive current - regulates voltage, corrects power factor, balances loads and filters harmonics.
- **UPQC (Unified Power Quality Conditioner):** combines series and shunt active filters - the series part corrects voltage disturbances and the shunt part corrects current harmonics and reactive power. The most complete conditioner, but costly.

Configuration and working: each uses a VSI with a DC-link capacitor, coupling inductors or transformers, and a control scheme (p-q theory, synchronous reference frame) to generate references.

## Power factor correction
- **Single-phase active PFC converter:** the classic boost topology - diode bridge → boost inductor → MOSFET → output capacitor, controlled so the input current follows the rectified sine envelope. Control block diagram: a voltage error amplifier sets the current-reference amplitude; a multiplier shapes the reference by |vin|; a current loop with PWM drives the switch. Result: near-unity PF with sinusoidal current.

## Grounding and wiring
Reasons for grounding: safety (touch voltage), fault return path, voltage reference, and lightning/surge dissipation.

Wiring and grounding problems: loose connections, shared neutral, isolated ground, incorrect neutral-earth bonding, undersized neutral, long ground loops, and reversed receptacle polarity.

Solutions: single-point neutral-ground bonding at the service, adequate conductor sizing, separate neutrals, grounded metal enclosures, and periodic inspection.

**Exam tip:** Compare passive and active filters in a table - cost, adaptability, resonance and rating.

## Quick self-check
1. What does a DVR do? - Restores load voltage during sags and swells by injecting a series voltage.
2. Main demerit of passive filters? - Fixed tuning and possible resonance.
3. What distinguishes UPQC? - It combines series and shunt compensation for both voltage and current quality.
