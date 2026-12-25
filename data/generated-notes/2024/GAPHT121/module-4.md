# Physics for Information Science (GAPHT121) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies the p-n junction to practical devices: rectifiers, Zener and tunnel diodes, lasers, photodetectors, solar cells and LEDs, focusing on construction, working and characteristics.

## Rectifiers: half-wave and full-wave
A rectifier converts AC to pulsating DC using the unidirectional conduction of a diode.
- **Half-wave:** one diode conducts during one half-cycle; output frequency equals input, ripple is high. Efficiency η = 40.6%, ripple factor r = 1.21.
- **Full-wave:** centre-tap (two diodes) or bridge (four diodes) conducts on both half-cycles; output frequency is double the input. Efficiency η = 81.2%, ripple factor r = 0.48.
- A filter capacitor smooths the output; the bridge rectifier avoids a centre-tapped transformer.
**Exam tip:** Compare the two on efficiency, ripple factor, output frequency and transformer requirements - a standard table question.

## Zener diode: V-I characteristics
A heavily doped p-n diode designed to operate in reverse breakdown.
- Forward characteristics resemble an ordinary diode; in reverse, at the Zener voltage V_Z the current rises steeply with almost constant voltage.
- Two mechanisms: Zener breakdown (tunnelling, below ~5 V) and avalanche breakdown (impact ionization, above ~5 V).
- Used as a voltage regulator in reverse bias with a series resistor.
**Exam tip:** Draw the I-V curve showing V_Z and explain regulation with the series resistor.

## Tunnel diode: V-I characteristics
A very heavily doped p-n junction where tunnelling dominates at low forward bias.
- The characteristic shows a peak current I_p at V_p, a valley current I_v at V_v, then normal diode behaviour; the region between peak and valley has **negative differential resistance**.
- Enables high-frequency oscillators and amplifiers by cancelling losses in a tuned circuit.
**Exam tip:** Sketch the curve with peak, valley, negative-resistance region labelled and explain it via tunnelling.

## Semiconductor laser: construction and working
Construction: a heavily doped p-n junction (often a heterostructure such as GaAs/AlGaAs), with mirrored cleaved ends forming an optical cavity.
- Population inversion: forward bias injects carriers so that stimulated emission exceeds absorption.
- Optical feedback from the cavity selects modes; photons amplify coherently, producing monochromatic, coherent, highly directional light.
- Applications: fibre-optic communication, barcode readers, DVDs, laser printers and sensing.
**Exam tip:** Mention population inversion, stimulated emission and optical feedback - those three carry the marks.

## Photodetectors: junction and PIN photodiodes
Photodiodes are reverse-biased junctions; absorbed photons create electron-hole pairs, increasing reverse current in proportion to light intensity.
- **Junction photodiode:** simple p-n structure, thin depletion region, moderate response.
- **PIN photodiode:** an intrinsic layer between p and n widens the depletion region, raising responsivity and speed; used in optical receivers.
- Figures of merit: responsivity, dark current, response time, quantum efficiency.
**Exam tip:** Explain why reverse bias is used - it strengthens the field and reduces junction capacitance.

## Solar cells: I-V characteristics, efficiency and panel stringing
A solar cell is a large-area p-n junction that converts photons into electron-hole pairs collected by the built-in field.
- I-V characteristic: short-circuit current I_sc, open-circuit voltage V_oc, fill factor FF = P_max/(I_sc V_oc), efficiency η = P_max/P_in.
- Efficiency for silicon cells is typically 15-25%; losses include reflection, recombination and thermalization of high-energy photons.
- **Stringing:** cells in series add voltages (same current must flow), in parallel add currents; matched cells and bypass diodes are needed to avoid mismatch losses and hot spots.
**Exam tip:** Sketch the I-V curve in the fourth quadrant and mark I_sc, V_oc and the maximum power point.

## LED: working and applications
A forward-biased p-n junction where injected electron-hole pairs recombine radiatively, emitting photons of energy ≈ E_g.
- Colour depends on band gap: infrared (GaAs), red (GaAsP), blue (GaN).
- Advantages: low power, long life, fast switching; applications: displays, indicators, lighting, optical communication.
**Exam tip:** State that λ ≈ hc/E_g - a quick numerical question is common.

## Quick self-check
1. **Which rectifier has the higher efficiency?** Full-wave (81.2% vs 40.6%).
2. **What special property does a tunnel diode exhibit?** Negative differential resistance between peak and valley.
3. **What is the fill factor of a solar cell?** FF = P_max/(I_sc V_oc).
