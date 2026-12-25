# S2 CHEMISTRY FOR INFORMATION SCIENCE AND ELECTRICAL SCIENCE (GXCYT122) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module applies electrochemistry to engineering materials: electrode potentials and cells, reference electrodes, pH and conductivity measurement, batteries and fuel cells, and the mechanisms and prevention of corrosion. It links fundamental thermodynamics to practical devices and to the durability of metals.

## Electrochemical cell and electrode potential
An electrochemical cell converts chemical energy into electrical energy (galvanic cell) or the reverse (electrolytic cell). It consists of two electrodes dipped in electrolytes, connected externally by a wire and internally by a salt bridge. The **electrode potential** is the potential of an electrode relative to a standard hydrogen electrode (SHE). For a metal dipped in its own ion solution, M^(n+) + ne⁻ ⇌ M.

## Nernst equation
For a single electrode:
  E = E° - (2.303RT/nF) log(1/[M^(n+)])
At 298 K, E = E° + (0.0591/n) log[M^(n+)].

For a cell: Ecell = Ecathode - Eanode, or
  Ecell = E°cell - (0.0591/n) log([products]/[reactants]).

**Tiny numerical example:** Zn | Zn²⁺(0.1 M) || Cu²⁺(0.01 M) | Cu. With E°cell = 1.10 V and n = 2:
E = 1.10 - (0.0591/2) log([Zn²⁺]/[Cu²⁺]) = 1.10 - 0.0296·log(10) = 1.070 V.

## Reference electrodes
- **SHE:** Pt foil coated with platinum black, dipped in 1 M H⁺, with H2 gas at 1 atm; assigned E° = 0.00 V. It is the primary standard but is inconvenient to use.
- **Calomel electrode (Hg/Hg2Cl2 in KCl):** Hg in contact with mercurous chloride paste and KCl solution. Construction: a glass tube with Hg at the bottom, a paste of Hg2Cl2, and KCl filling, with a Pt wire lead and a porous plug. Its potential depends on KCl concentration (e.g. +0.242 V vs SHE for saturated KCl). It is stable, reproducible and easy to set up.

## Electrochemical series and applications
The electrochemical series lists standard reduction potentials. Elements with more negative potentials (K, Na, Zn, Fe) are stronger reducing agents and are more easily oxidised. Applications: predicting displacement reactions, choosing sacrificial anodes for cathodic protection, ordering metals by reactivity, and estimating cell emf.

## Glass electrode and pH measurement
A glass electrode is a thin glass bulb containing 0.1 M HCl with a Ag/AgCl internal electrode. A potential develops across the glass membrane proportional to the H⁺ concentration difference; combined with a calomel reference electrode it forms a pH cell:
  E = Eref - Eglass, and E ≈ 0.0591(pH) at 298 K (one pH unit gives about 59 mV).
The pH meter is calibrated with buffer solutions of known pH. Glass electrodes have a wide range, high selectivity and fast response, but are fragile and must be kept hydrated.

## Conductivity measurement
Conductance G = 1/R; conductivity κ = G·(l/A) = cell constant × G. A digital conductivity meter applies an AC voltage to a conductivity cell (two platinised electrodes of known geometry) and displays κ in S/cm or S/m. Cell constant is found using a standard KCl solution. Applications: purity of water, concentration of solutions, and industrial process control.

## Li-ion battery and H2-O2 fuel cell
**Li-ion battery:** a graphite anode, a Li-metal-oxide cathode (e.g. LiCoO2), and a non-aqueous electrolyte. During discharge, Li⁺ de-intercalates from graphite (oxidation) and intercalates into the metal oxide (reduction), with electrons flowing through the external circuit. It has high energy density, no memory effect and a long life.

**H2-O2 fuel cell (acid electrolyte):** hydrogen is oxidised at the anode (H2 → 2H⁺ + 2e⁻) and oxygen is reduced at the cathode (O2 + 4H⁺ + 4e⁻ → 2H2O), giving water as the only product. It converts chemical energy directly into electricity with high efficiency and zero local emissions.

## Corrosion
**Electrochemical mechanism.** Metals corrode through local galvanic cells formed by differences in surface condition, oxygen concentration or stress.
- *Acidic medium:* anodic reaction M → M^(n+) + ne⁻; cathodic reaction 2H⁺ + 2e⁻ → H2 (hydrogen evolution).
- *Alkaline/neutral medium:* anodic reaction as above; cathodic reaction O2 + 2H2O + 4e⁻ → 4OH⁻ (oxygen absorption).
The metal ions may form oxide/hydroxide products (rust: hydrated Fe2O3).

**Galvanic series** ranks metals by their actual potentials in seawater, which is more practical than the electrochemical series because it includes alloy behaviour.

## Corrosion control
- **Sacrificial anodic protection:** a more active metal (Zn, Mg, Al) is connected to the structure and corrodes in its place.
- **Impressed current cathodic protection:** an external DC supply makes the structure the cathode and an inert anode corrodes instead.
- **Electroplating of copper:** the object is the cathode in a CuSO4 bath with a copper anode; Cu²⁺ is reduced and deposited as a smooth coating.
- **Electroless plating of copper:** autocatalytic reduction of Cu²⁺ (e.g. with formaldehyde) on a catalysed surface, giving a uniform deposit on insulators as well as metals.

**Exam tip:** For corrosion questions, always write both the anodic and cathodic half-reactions for acidic and alkaline media, then list control methods.

## Quick self-check
1. **Write the Nernst equation for a single electrode at 298 K.** E = E° + (0.0591/n) log[M^(n+)] for M^(n+)/M.
2. **Why is a calomel electrode preferred over SHE in the lab?** It is compact, stable and reproducible, and does not need hydrogen gas.
3. **What is the cathodic reaction in neutral-alkaline corrosion?** O2 + 2H2O + 4e⁻ → 4OH⁻ (oxygen absorption).
