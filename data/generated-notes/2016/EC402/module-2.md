# Nanoelectronics (EC402) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the novel MOS structures that improve electrostatic control over the channel: silicon-on-insulator devices, multiple-gate transistors such as the double-gate and FinFET, and the engineering techniques used to optimise their performance.

## Silicon-on-insulator devices
SOI places a thin silicon film on an insulating buried oxide (BOX).
- **Fully depleted (FD) SOI:** the film is thin enough that the body is fully depleted in inversion - low leakage, no kink effect, near-ideal subthreshold slope.
- **Partially depleted (PD) SOI:** the film is thicker, leaving a floating neutral body - history-dependent behaviour and the kink effect, but more robust manufacturing.
Advantages: reduced junction capacitance, latch-up immunity, better isolation and lower short-channel effects. Challenges: floating-body effects and self-heating.

## Multiple-gate MOSFETs
Multiple gates wrap the channel and improve gate control:
- **Double-gate (DG) MOSFET:** gates on two sides of a thin body; the channel is fully depleted.
- **FinFET:** the channel is a vertical fin and the gate wraps it on two or three sides; fin width largely sets the effective body thickness.
- **Nanowire (gate-all-around):** a wire channel surrounded by the gate - the strongest control.
Key points: more gate area over the channel gives stronger gate-to-channel coupling, and the body thickness or fin width should be less than roughly one third of the channel length for good control.

## Natural length and short-channel effects
For multigate structures the scaling behaviour is described by the natural length, approximately

λ = sqrt(ε_Si · t_Si · t_ox / (η · ε_ox))

where t_Si is the body thickness, t_ox the oxide thickness, ε_Si and ε_ox the permittivities, and η counts the effective number of gates. A device is well controlled when L ≳ 5λ. Thinner bodies and thinner, higher-K oxides reduce λ, suppressing DIBL and threshold roll-off.

**Exam tip:** Explain why a double-gate device has roughly half the natural length of a single-gate SOI device.

## Performance optimization
- **Fin geometry:** fin width, height and pitch set drive current and packing density; narrower fins improve control but reduce current per fin.
- **Crystal orientation:** mobility depends on surface orientation, for example (100) favours electrons and (110) favours holes.
- **Fins on bulk silicon:** bulk FinFETs avoid costly SOI wafers but need careful fin isolation and doping.
- **Gate stack and work function:** polysilicon gates suffer depletion and pinning; metal gates with tunable work function set V_T; high-K dielectrics reduce EOT.
- **Mobility and strain engineering:** tensile or compressive strain raises electron or hole mobility. Techniques include nitride stress liners, embedded SiGe (compressive, for PMOS) and SiC (tensile, for NMOS) source/drain, strain from the gate electrode, substrate strain, and strained silicon on insulator.

## Quick self-check
1. What distinguishes FD SOI from PD SOI? - FD has a fully depleted thin film; PD leaves a floating neutral body.
2. Why do multiple gates reduce short-channel effects? - Better electrostatic control lowers the natural length.
3. Name two strain-engineering techniques. - Nitride stress liners and embedded SiGe source/drain.
