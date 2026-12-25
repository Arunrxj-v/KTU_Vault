# Engineering Chemistry (CYT100) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers electrochemistry and corrosion: cell types, electrodes and reference electrodes, the Nernst equation and its applications, conductivity, the lithium-ion cell, and the electrochemical mechanism of corrosion with protective methods.

## Electrolytic vs Electrochemical Cells
- An **electrochemical (galvanic) cell** converts chemical energy into electrical energy; the redox reaction is spontaneous, with electrons flowing from anode (oxidation) to cathode (reduction) through an external circuit.
- An **electrolytic cell** uses external electrical energy to drive a non-spontaneous reaction (electrolysis, electroplating).
- In both, oxidation occurs at the anode and reduction at the cathode; the sign convention of electrodes differs between the two arrangements.
- Daniel cell: `Zn | Zn2+ || Cu2+ | Cu`, with `E_cell = E_cathode - E_anode`.

## Electrodes and Reference Electrodes
- Electrodes are classified as metal-metal ion, gas (hydrogen), metal-insoluble salt (calomel, Ag/AgCl), and redox electrodes.
- **SHE (Standard Hydrogen Electrode):** `Pt | H2 (1 atm) | H+ (1 M)` at 25 °C; assigned `E° = 0.00 V` by convention. It is the primary reference but inconvenient to use.
- **Calomel electrode:** `Hg | Hg2Cl2(s) | KCl`; saturated KCl gives about +0.242 V vs SHE at 25 °C. It is stable, reusable, and used to determine single electrode potentials by measuring `E_cell` with the unknown electrode.
- **Glass electrode:** a thin glass membrane whose potential depends on `pH`; combined with a calomel reference it forms the pH meter. Working: `E = E° - 0.0591 pH` at 25 °C, calibrated with buffer solutions.

## Single Electrode Potential and Helmholtz Double Layer
- **Single electrode potential** is the potential difference developed between an electrode and the surrounding solution; absolute values cannot be measured, only differences against a reference.
- **Helmholtz electrical double layer:** at a metal-solution interface, charges on the metal and counter-charges in solution form two layers like a capacitor, giving rise to the electrode potential. Ion adsorption and orientation of dipoles contribute beyond the simple Helmholtz picture.

## Nernst Equation
- For `aA + ne- → bB`: `E = E° - (0.0591/n) log([B]^b/[A]^a)` at 25 °C.
- For a full cell, `E_cell = E°_cell - (0.0591/n) log Q`.
- Applications: finding cell EMF at non-standard concentrations, determining pH, calculating equilibrium constants (`E° = (0.0591/n) log K`), potentiometric titrations and corrosion prediction.
- EMF varies with temperature because both `E°` and the Nernst term depend on `T`.

## Potentiometric Titration (Redox)
- The EMF of a cell containing the analyte is measured as titrant is added; the endpoint appears as a sharp jump in potential.
- Plot E versus volume (or ΔE/ΔV versus volume); the endpoint is the maximum of the derivative plot.
- In redox titrations, `KMnO4` is used in acidic medium because its reduction potential is high enough to oxidize the analyte. Dilute HCl is unsuitable (chloride can be oxidized to chlorine), while dilute H2SO4 is the standard acid medium.

## Lithium-Ion Cell
- Construction: a lithium metal-oxide cathode (e.g., `LiCoO2`), a graphitic carbon anode, a Li-ion-conducting electrolyte, and a separator.
- Charging: Li+ leaves the cathode and intercalates into graphite; discharging reverses the flow, with electrons doing work in the external circuit.
- Reactions (simplified): `LiCoO2 + C ⇌ Li(1-x)CoO2 + Li_xC`.
- Advantages: high energy density, no memory effect, low self-discharge; drawbacks: need for protection circuits, aging and thermal runaway risk. When fully charged the anode is lithiated graphite, not metallic lithium.

## Conductivity
- Conductance `G = 1/R` (siemens); conductivity `κ = G·l/A` (S cm-1); molar conductivity `Λ = 1000κ/C` (S cm2 mol-1).
- Measured with a conductivity cell and alternating current (to avoid polarization). `Λ` increases with dilution for weak electrolytes, and slightly for strong ones.

## Corrosion - Electrochemical Mechanism
- Iron in a moisture film forms an anode (`Fe → Fe2+ + 2e-`) and a cathode where oxygen or H+ is reduced.
- In oxygen-rich neutral/basic environments: `O2 + 2H2O + 4e- → 4OH-`; the Fe(OH)2 produced is oxidized to rust `Fe2O3·xH2O`.
- In oxygen-deficient acidic environments: `2H+ + 2e- → H2` (hydrogen evolution); in basic environments, the oxygen-reduction path dominates.
- **Galvanic series** ranks metals by potential in seawater; it differs from the electrochemical series because it reflects actual environment, alloys and oxide films.
- **Cathodic protection:** attach a more active metal (sacrificial anode, e.g., Zn) or apply an external negative potential (impressed current).
- **Electroless plating:** deposition without electricity using a reducing agent - copper from formaldehyde-reduced Cu2+ baths, nickel from hypophosphite-reduced Ni2+ baths.

## Quick self-check
1. Why is SHE assigned zero potential? - It is the arbitrary reference against which all other electrode potentials are measured.
2. How does pH follow from the glass electrode? - Its potential varies linearly with pH, `E = E° - 0.0591 pH`.
3. Why is HCl avoided in KMnO4 titrations? - Chloride can be oxidized by permanganate, consuming the titrant.
