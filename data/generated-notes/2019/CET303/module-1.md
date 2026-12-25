# Design of Concrete Structures (CET303) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the foundation of reinforced concrete design: the material behaviour of concrete and steel, the limit state philosophy of IS 456:2000, and the design of singly reinforced rectangular beams for flexure, shear, bond and torsion. Expect numerical problems on every limit state.

## Properties of concrete and steel
Concrete is strong in compression but weak in tension; steel reinforcement carries the tension.
- **Concrete grades** M20 and above are used for reinforced concrete; `fck` is the characteristic cube strength at 28 days.
- **Design stress block (IS 456):** the concrete stress is parabolic up to a strain of 0.002 and rectangular from 0.002 to the ultimate strain 0.0035. The design compressive strength is `0.67 fck / 1.5 = 0.446 fck`.
- **Steel grades** are Fe250, Fe415 and Fe500. The design yield strength is `0.87 fy` (`fy / 1.15`), and `Es = 2 × 10^5 MPa`.
- Ductility of steel gives RC beams their warning before failure.

## Limit state design philosophy
A **limit state** is the state at which a structure becomes unfit for its intended use.
- **Limit state of collapse** (strength): flexure, shear, torsion, compression, bond.
- **Limit state of serviceability**: deflection and cracking at working loads.
- Partial safety factors: on loads `γf` (about 1.5) and on materials `γm` (1.5 for concrete, 1.15 for steel). Design strength = characteristic strength / γm; design load = characteristic load × γf.
- **Exam tip:** state the two limit states first in any theory answer - most marks are for the definitions and the γm values.

## Flexure: singly reinforced rectangular beams
Assumptions: plane sections remain plane, perfect bond between steel and concrete, and tensile strength of concrete is neglected.
- Neutral axis depth: `xu/d = 0.87 fy Ast / (0.36 fck b d)`.
- Moment of resistance: `Mu = 0.36 fck b xu (d − 0.42 xu) = 0.87 fy Ast (d − 0.42 xu)`.
- Limiting values: `xu,max/d = 0.53` (Fe250), `0.48` (Fe415), `0.46` (Fe500). For Fe415, `Mu,lim = 0.138 fck b d²`.
- A section is **under-reinforced** when `xu < xu,max` (ductile failure), **balanced** when equal, and **over-reinforced** when greater - the last is brittle and not allowed.
- **Exam tip:** always check `Ast ≤ 0.04 b D` and `≥ 0.85 b d / fy` (IS 456 Cl 26.5.1.1).

## Shear
- Nominal shear stress `τv = Vu / (b d)`; design shear strength `τc` comes from IS 456 Table 19 using `pt = 100 Ast/(b d)` and `fck`.
- Maximum shear stress `τc,max` (Table 20) must not be exceeded; if `τv > τc,max`, redesign the section.
- Shear reinforcement (stirrups) carries `Vus = 0.87 fy Asv d / sv = Vu − τc b d`.
- Minimum shear reinforcement: `Asv/(b sv) ≥ 0.4 / (0.87 fy)`.
- **Exam tip:** remember the three ranges - `τv ≤ τc` (minimum stirrups still required), `τc < τv ≤ τc,max` (design stirrups), `τv > τc,max` (increase section).

## Bond, anchorage, development length and splicing
- **Development length** `Ld = φ σs / (4 τbd)`, where `τbd` is the bond stress from IS 456 Cl 26.2.1.1.
- At a support, `Ld ≤ 1.3 M1/V + Lo` (Cl 26.2.3.3).
- **Splicing:** lap length in tension equals `Ld`; compression laps may be shorter (IS 456 Cl 26.2.5).
- Anchorage ensures the bar force is transferred to concrete without slipping.

## Torsion in beams
- Equivalent shear: `Ve = Vu + 1.6 T/b`; equivalent moment: `Me1 = Mu + Mt`, with `Mt = T(1 + D/b)/1.7`.
- Transverse reinforcement is designed for `τve = Ve/(b d)`, and longitudinal steel for `Me1`.
- Torsion is rarely a pure problem - it comes with bending and shear.

## Quick self-check
1. What is `xu,max/d` for Fe415 steel? - 0.48.
2. For M20 concrete with Fe415, what is `Mu,lim`? - `0.138 fck b d²`.
3. Why is development length provided at supports? - To anchor the tensile force in bars where bending moment is zero or reverses.
