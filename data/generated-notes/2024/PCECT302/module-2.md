# Solid State Devices (PCECT302) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies the carrier-transport ideas of Module 1 to the two most important device structures: the PN junction and the bipolar junction transistor. It develops the junction electrostatics and diode law, then explains BJT action, base-width modulation and the current components that lead to the transistor's terminal characteristics.

## PN junction at equilibrium
When p- and n-type regions meet, electrons and holes diffuse across the metallurgical junction and leave behind fixed ionised donors and acceptors. The resulting space charge sets up an electric field that opposes further diffusion, so the net current is zero. The contact potential is Vbi = VT ln(NAND/ni²), with VT = kT/q ≈ 26 mV at room temperature. Under the depletion approximation the charge density is constant on each side, so Poisson's equation gives a triangular field and a parabolic potential; charge neutrality requires xpNA = xnND, and the depletion width is W = √[(2εs/q)(1/NA + 1/ND)(Vbi − V)].

- The field points from the n-side to the p-side.
- Most of the potential drop occurs in the lighter-doped region.
- Energy bands bend by qVbi across the junction.

**Exam tip:** Practise sketching charge, field, potential and band diagram for an abrupt junction; they are commonly asked together.

## Biased PN junction and the ideal diode equation
Forward bias (p positive) lowers the barrier to Vbi − VF, narrows the depletion region, and allows minority-carrier injection. Reverse bias raises the barrier to Vbi + VR and widens the region. The ideal diode equation is I = I0[exp(V/VT) − 1], with reverse saturation current I0 = qA ni² (Dp/(ND Lp) + Dn/(NA Ln)). In forward bias I ≈ I0 exp(V/VT); in reverse bias I ≈ −I0, with breakdown at large negative voltage.

**Exam tip:** Note that I0 depends on ni², so it rises sharply with temperature, and it is proportional to the diffusion lengths and inversely to doping.

## Bipolar junction transistor: action and base-width modulation
In an n-p-n BJT the emitter-base junction is forward biased and the collector-base junction is reverse biased. Electrons injected from the emitter diffuse across the thin base, and most are swept into the collector, giving transistor action with α = IC/IE close to one and β = IC/IB = α/(1 − α). Base-width modulation (Early effect): changing VCB changes the effective neutral base width, altering the base minority charge and therefore IC; the extrapolated voltage at which IC would vanish is the Early voltage VA, and the output resistance is ro ≈ VA/IC.

**Exam tip:** The Early effect explains the finite slope of the output characteristics; link it to ro and to the variation of β with VCE.

## Current components and derivation
The current components are the emitter electron current IEn, the hole current injected into the emitter IEp, the base recombination current Ir, and the collector current IC = IEn − Ir (for n-p-n). Hence IE = IEn + IEp and IB = IEp + Ir. To derive IC, the base minority concentration is nB(0) = nB0 exp(VBE/VT) at the emitter edge and approximately zero at the collector edge; the diffusion equation gives a linear profile for a short base, so IC ≈ qA Dn nB0/WB exp(VBE/VT). This matches the exponential input characteristic and shows IC ∝ 1/WB.

**Exam tip:** State the assumptions (low injection, short base, negligible recombination) before the derivation; marks are often given for them.

## Quick self-check
1. Why does the depletion width grow on reverse bias? Because the potential drop across the junction increases to Vbi + VR.
2. What is the Early effect? Base-width modulation by VCB, giving a finite output resistance.
3. Which current components are wasted in a BJT? The hole current injected into the emitter and the base recombination current.
