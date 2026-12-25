# Basics Of Electrical & Electronics Engineering (EST130) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces semiconductor devices: passive components and their specifications, the PN junction diode and avalanche breakdown, and the bipolar junction transistor with its configurations and characteristics.

## Evolution of Electronics and Passive Components
Electronics evolved from vacuum tubes to discrete transistors, integrated circuits, and nano-electronics.

- **Resistors:** types - carbon film, metal film, wire wound; specifications - resistance, tolerance, power rating. Colour code: black 0, brown 1, red 2, orange 3, yellow 4, green 5, blue 6, violet 7, grey 8, white 9; gold ±5%, silver ±10%. For Blue-Grey-Yellow-Gold: 68 × 10⁴ Ω = 680 kΩ ±5%, i.e. 646-714 kΩ.
- **Capacitors:** ceramic, electrolytic, film; specifications - capacitance, tolerance, voltage rating; energy ½CV².
- **Inductors:** air-core, ferrite, iron-core; specifications - inductance, current rating; energy ½LI².

## PN Junction Diode
A PN junction is formed by doping a semiconductor with p-type and n-type impurities.

- At the junction, electrons and holes diffuse and recombine, leaving a **depletion region** and a **potential barrier** (≈0.7 V for silicon, 0.3 V for germanium).
- **Forward bias:** barrier lowered, current increases exponentially above the knee voltage.
- **Reverse bias:** barrier widened, only a small leakage current flows until breakdown.
- **Avalanche breakdown:** at high reverse voltage, accelerated carriers collide with lattice atoms and create more electron-hole pairs - an avalanche multiplication that makes the diode conduct heavily. It is a non-destructive mechanism if current is limited.
- **V-I characteristics:** forward region (exponential), reverse region (small current), breakdown region (sudden increase). A Zener diode operates in the reverse breakdown region with a stable voltage.

## Bipolar Junction Transistor (BJT)
A BJT has three doped regions - emitter (E), base (B) and collector (C) - forming two junctions: PNP or NPN.

- **Operation (NPN, active region):** the emitter-base junction is forward biased and the collector-base junction reverse biased; electrons injected from the emitter cross the thin base and are collected, while base current is small.
- **Current relations:** IE = IB + IC; α = IC/IE (CB), β = IC/IB (CE). β = α/(1-α) and α = β/(1+β).
- **Configurations:** common base (CB), common emitter (CE) and common collector (CC), each with its own input/output characteristics and gain relations.
- **CE input characteristics:** IB vs VBE at constant VCE - like a forward-biased diode.
- **CE output characteristics:** IC vs VCE for different IB - active, saturation and cut-off regions. CE gives high current and voltage gain and is the most used amplifier configuration.

**Exam tip:** in an NPN transistor, the arrow on the emitter points *out*; for PNP it points *in* - this fixes the polarity of the supply.

## Quick self-check
1. What is the colour code value of Blue, Grey, Yellow, Gold? → 680 kΩ ±5%.
2. Explain avalanche breakdown. → Impact ionisation at high reverse field creates a chain of electron-hole pairs, allowing large reverse current.
3. Relate α and β. → β = α/(1-α) or α = β/(1+β).
