# SOLID STATE DEVICES (EC203) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers metal–semiconductor contacts and the MOS capacitor, then derives the MOSFET drain current in the linear and saturation regions. These are the foundations of CMOS technology.

## Metal–semiconductor contacts
- Electron affinity χ = energy from the vacuum level to the conduction-band edge; work function Φ_M = energy from vacuum to the metal Fermi level.
- Ohmic contact: low barrier or a heavily doped semiconductor (tunnelling), giving a linear I–V with a small voltage drop. Rectifying (Schottky) contact: barrier Φ_B = Φ_M − χ for n-type, giving exponential I–V.
- Schottky diode equation: J = A* T² e^(−qΦ_B/kT)(e^(qV/kT) − 1); it is a majority-carrier device with no stored minority charge, hence fast.

## Ideal MOS capacitor
- Structure: metal–oxide–semiconductor. The flat-band voltage V_FB accounts for the work-function difference and oxide charge.
- For a p-substrate: accumulation at V_G < 0 (holes at the surface); depletion at small V_G > 0; inversion at large V_G (electron inversion layer).
- Surface potential ψ_s; threshold voltage V_T = V_FB + 2φ_F + √(2ε_s q N_A (2φ_F))/C_ox, with φ_F = (kT/q) ln(N_A/n_i) and C_ox = ε_ox/t_ox.
- C–V characteristics: C_ox in accumulation, falling through depletion (C = ε_s/W_d equal to the series combination) to a minimum at inversion, rising again at low frequency; high frequency saturates near C_min.
- Body effect: V_T = V_T0 + γ(√(2φ_F + V_SB) − √(2φ_F)), with γ = √(2qε_s N_A)/C_ox.
- Real surfaces: work-function difference, fixed oxide charge and interface traps shift V_FB and distort the C–V curve.

## MOSFET drain current
- Enhancement n-channel device: above threshold a channel forms; the gradual-channel approximation integrates Q_n(y) = −C_ox(V_GS − V_T − V(y)).
- Linear region (V_DS < V_GS − V_T): I_D = μ_n C_ox (W/L)[(V_GS − V_T)V_DS − V_DS²/2].
- Saturation (V_DS ≥ V_GS − V_T): I_D = (μ_n C_ox/2)(W/L)(V_GS − V_T)²(1 + λV_DS).
- Drain characteristics: I_D versus V_DS for various V_GS; transfer characteristic: I_D versus V_GS is parabolic in saturation.
**Exam tip:** the gradual-channel derivation and the boundary V_DS(sat) = V_GS − V_T are frequently examined.

## Quick self-check
1. What distinguishes an ohmic from a rectifying metal–semiconductor contact? - Barrier height/width: ohmic has a low barrier or heavy doping (tunnelling, linear I–V); rectifying has a significant barrier (exponential I–V).
2. Give the threshold voltage of an ideal MOS capacitor. - V_T = V_FB + 2φ_F + √(2ε_s q N_A · 2φ_F)/C_ox.
3. What is the saturation condition of a MOSFET? - V_DS ≥ V_GS − V_T, after which I_D ≈ (μ_n C_ox/2)(W/L)(V_GS − V_T)².
