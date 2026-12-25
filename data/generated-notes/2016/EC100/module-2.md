# Basics Of Electronics Engineering (EC100) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the semiconductor devices at the heart of electronics: intrinsic and extrinsic semiconductors, the PN junction diode and its V-I characteristics, special diodes (Zener, photo diode, LED, solar cell), and the bipolar junction transistor with its common-emitter characteristics. These devices are the building blocks for rectifiers, amplifiers and digital circuits studied later.

## PN junction diode
A PN junction is formed by joining p-type and n-type semiconductors.

- p-type: doped with acceptors (holes as majority carriers); n-type: donors (electrons). Intrinsic semiconductors are pure (e.g. Si, Ge).
- At the junction, diffusion of carriers creates a depletion region with a barrier potential (≈0.7 V for Si, 0.3 V for Ge).
- Forward bias (p positive): barrier lowered, current flows; reverse bias: barrier raised, only small leakage current.
- V-I characteristics: exponential rise beyond the knee voltage in forward direction; breakdown at the reverse breakdown voltage.
- Ideal diode: a switch - short when forward biased, open when reverse biased.

**Exam tip:** Sketch the V-I curve marking knee voltage, reverse saturation current and breakdown voltage - a standard diagram question.

## Zener diode, photo diode, LED and solar cell
Special diodes exploit different junction phenomena.

- Zener diode: heavily doped diode operated in reverse breakdown; the voltage across it stays nearly constant - used as a voltage regulator and reference.
- Photo diode: reverse biased; current increases with light intensity - used in light sensors, remote receivers.
- LED (Light Emitting Diode): forward biased; electrons recombining with holes emit photons. Colour depends on the semiconductor material (band gap). Needs a series resistor to limit current.
- Solar cell: large-area PN junction that converts light into electrical energy (photovoltaic effect) when illuminated.

**Exam tip:** Compare LED vs photo diode (emitter vs detector) and explain why the Zener is always used reverse biased.

## Bipolar Junction Transistor (BJT)
A BJT has two junctions and three terminals: emitter, base, collector.

- Structures: NPN and PNP - two back-to-back PN junctions; the thin base is lightly doped, emitter heavily doped.
- Operating principle: the base-emitter junction is forward biased and the collector-base junction reverse biased (active region); a small base current controls a large collector current.
- Current relations: `IE = IB + IC`, `IC = βIB`, `α = IC/IE`, `β = α/(1-α)`.
- Regions: cutoff (both off - switch OFF), saturation (both on - switch ON), active (amplifier).

**Exam tip:** State that the BJT is a current-controlled device, unlike a MOSFET (voltage-controlled).

## CE input and output characteristics (NPN)
The common-emitter configuration uses the emitter as the common terminal.

- Input characteristics: `IB` vs `VBE` at constant `VCE` - looks like a forward-biased diode curve; dynamic input resistance `r_in = ΔVBE/ΔIB`.
- Output characteristics: `IC` vs `VCE` for different `IB` values - shows the active region (flat, current set by IB), saturation region (steep rise) and cutoff.
- From the curves: `β = ΔIC/ΔIB` at constant `VCE`.
- CE gives both current and voltage gain, and 180° phase inversion between input and output.

**Exam tip:** Label all three regions on the output curves and show how β is calculated from two curves - a typical lab/exam task.

## Quick self-check
1. What is the barrier potential of a silicon diode? - About 0.7 V.
2. Why is a Zener diode used reverse biased? - Its constant breakdown voltage provides a stable reference/regulator.
3. In a BJT, what does β represent? - The DC current gain `IC/IB`.
