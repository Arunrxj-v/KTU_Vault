# Solid State Devices (PCECT302) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from junctions to interface devices: metal-semiconductor contacts, the MOS capacitor, and the MOSFET. It combines band diagrams with electrostatics to explain rectification, inversion and the drain-current law that underpins modern digital and analog design.

## Metal-semiconductor contacts
The electron affinity χs is the energy from the conduction-band edge to vacuum; the work function ΦM is the energy from the Fermi level to vacuum. For an n-type semiconductor the ideal Schottky barrier is ΦB = ΦM − χs. If ΦM > Φs, electrons are depleted and the contact rectifies; if ΦM < Φs, electrons accumulate and the contact is ohmic. Heavily doped contacts are also ohmic because tunnelling dominates. The rectifying current-voltage characteristic follows I = Is[exp(V/nVT) − 1], with the saturation current depending exponentially on barrier height; forward bias lowers the barrier and reverse bias raises it.

**Exam tip:** Draw the flat-band energy diagram first; the barrier height can then be read directly.

## Ideal MOS capacitor
The MOS capacitor consists of a metal (or polysilicon) gate, an oxide, and a semiconductor. The flat-band voltage is VFB = ΦMS for an ideal structure with no oxide charge. As VG increases from negative to positive on a p-type substrate, the surface passes through accumulation (holes attracted), depletion (holes pushed away), and inversion (electrons form a channel). The surface potential φs is the band bending; strong inversion begins at φs = 2ΦF, where ΦF = VT ln(NA/ni). The threshold voltage is VT = VFB + 2ΦF + √(2qεsNA·2ΦF)/Cox, with Cox = εox/tox.

In the C-V plot the capacitance is Cox in accumulation, falls through depletion, and in strong inversion becomes approximately Cox at low frequency or the series combination of Cox and the depletion capacitance at high frequency. Real surfaces add interface states and fixed oxide charge, which shift and stretch the C-V curve. The body effect changes VT when the source is not at substrate potential: VT = VFB + 2ΦF + √(2qεsNA(2ΦF + VSB))/Cox.

**Exam tip:** Know the four regions and their band diagrams, plus the meaning of flat-band voltage, threshold voltage and surface potential.

## MOSFET drain-current equation
For an n-channel enhancement MOSFET the gradual-channel approximation gives the inversion charge Qn(y) = −Cox[VGS − V(y) − VT]. The drift current is ID = W μn |Qn| dV/dy; integrating from source (y = 0, V = 0) to drain (y = L, V = VDS) gives the linear region:
ID = μnCox (W/L)[(VGS − VT)VDS − VDS²/2], valid for VDS ≤ VGS − VT.
At pinch-off VDS = VGS − VT, and above it the current saturates:
ID = (μnCox/2)(W/L)(VGS − VT)²(1 + λVDS).
The drain characteristics are a family of parabolas rising with VGS; the transfer characteristic is approximately square-law.

**Exam tip:** State the gradual-channel assumptions and keep the factor ½ in saturation; dropping it is a common numerical slip.

## Quick self-check
1. What makes a metal-semiconductor contact ohmic? A low barrier or heavy doping that allows tunnelling.
2. At what surface potential does strong inversion start? φs = 2ΦF.
3. Why does the C-V curve saturate at high frequency in inversion? The inversion charge cannot follow the AC signal quickly, so the capacitance stays near its depletion minimum.
