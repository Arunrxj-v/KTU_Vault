# Nanoelectronics (ECT292) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module studies novel MOS devices that improve gate control over the channel: silicon-on-insulator (SOI) devices, multiple-gate devices such as double-gate MOSFETs, FinFETs and nanowires, and the design knobs (fin geometry, gate stack, work function, strain) used to optimise their performance.

## Silicon-on-insulator devices
SOI places a thin silicon film on a buried oxide (BOX) over a substrate, isolating the devices from the bulk.

- FD SOI (fully depleted): the silicon film is thin enough that it is fully depleted under the gate; no floating-body effects, excellent SCE control, low junction capacitance.
- PD SOI (partially depleted): a neutral region remains; faster than bulk in some cases but suffers floating-body effects (history dependence, kink effect).

Advantages: reduced junction capacitance, no latch-up, better isolation. Disadvantages: self-heating, higher wafer cost, and floating-body effects in PD SOI.

## Multiple-gate MOSFETs
Multiple gates wrap the channel and suppress short-channel effects.

- Double-gate MOSFET: gates on two sides; the channel is controlled from both, sharply reducing drain influence.
- FinFET: a thin silicon fin standing on its edge, with the gate wrapping three sides; it is a manufacturable quasi-double-gate. Channel length is along the fin, and current flows along the fin.
- Nanowire (gate-all-around): the gate surrounds the channel completely, giving the best electrostatic control.

**Natural length** λ is the scale over which drain potential decays in the channel:
λ = √(ε_Si t_ch t_ox/(ε_ox)) for a double gate, with t_ch the channel thickness. A shorter λ means less SCE. Gate-all-around has the smallest λ, then double gate, then single gate.

**Exam tip:** Rule of thumb: L must be several times λ (often L ≥ 5–6 λ) to control SCE.

## Multi-gate performance optimisation
- Fin geometry: fin width (T_fin), fin height (H_fin), and fin pitch. Narrower fins improve gate control but reduce drive current per fin; taller fins raise width per footprint. Fin pitch trades off drive current density against capacitance.
- Fin surface crystal orientation: mobility depends on the surface plane ((110) sidewalls vs (100)); process choices affect performance.
- Fins on bulk silicon: easier than SOI but needs careful isolation (STI) to avoid substrate leakage.
- Nanowires: full wrap-around gate, excellent SCE, but complex fabrication and quantum confinement effects in very small cross-sections.

## Gate stack and threshold control
- Gate stack: interfacial SiO2 plus high-K dielectric, giving thin EOT with low leakage.
- Gate patterning defines L and the fin/gate overlap.
- Threshold voltage requirements come from work function differences and doping. Polysilicon gates suffer depletion and Fermi-level pinning; metal gates avoid poly depletion and offer tunable work functions (by composition/thickness), enabling multi-V_T designs.

## Mobility and strain engineering
- Nitride stress liners: tensile for nMOS, compressive for pMOS.
- Embedded SiGe source/drain (compressive for pMOS) and SiC (tensile for nMOS).
- Local strain from the gate electrode and substrate strain.
- Strained silicon on insulator combines strain with SOI isolation.

**Exam tip:** Strain boosts mobility by modifying band structure and effective mass; it is one of the main performance levers after gate-length scaling slows.

## Quick self-check
1. What distinguishes FD SOI from PD SOI? The silicon film is fully depleted in FD SOI, eliminating the floating body.
2. Which device has the smallest natural length? Gate-all-around nanowire.
3. Name two strain-engineering techniques. Nitride stress liners and embedded SiGe S/D.
