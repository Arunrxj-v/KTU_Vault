# Design of Concrete Structures (CET303) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with shallow foundations - the design of isolated square and rectangular footings under axial load only - and with the modelling and design of a simple framed structure using structural analysis and design software. Both hand calculations and a software workflow are expected.

## Shallow foundations - general
- **Shallow foundation:** depth of foundation is small compared with its width (e.g. isolated, strip, raft footings). It transfers the column load to soil of adequate bearing capacity.
- Design is governed by two checks: **bearing pressure** on soil (service loads) and **structural strength** (factored loads): one-way shear, punching shear, bending and development length.
- **Exam tip:** state that footing area uses service (unfactored) load with 10% for self-weight, while reinforcement design uses 1.5 times the load.

## Design of square and rectangular footings
Step-by-step (axially loaded column `P`, safe bearing capacity `q`):
1. **Area** `A = 1.1 P / q`; for a square footing `L = B = √A`; for a rectangular footing choose `L/B` around 1.5-2.
2. **Net upward pressure** `pu = Pu / (L × B)` (factored).
3. **Punching shear:** check at the perimeter `d/2` from the column face, `τv = Pu / (2(b + d + D + d) d)` compared with `ks × 0.25√fck` where `ks` is from Cl 31.6.3.
4. **One-way shear:** check at `d` from the column face; `τv` must be `≤ τc` from Table 19.
5. **Bending moment** at the column face: `Mu = pu × B × ((L − a)/2)² / 2` for the cantilever projection; find `Ast`.
6. **Development length:** ensure `Ld ≤` projection available (or provide a bend).
7. Distribute steel uniformly in both directions (for a square footing both mats are the same).

## Worked mini-example
Column 400 × 400 mm, `P = 1000 kN`, `q = 200 kN/m²`, M25/Fe415:
- `A = 1.1 × 1000 / 200 = 5.5 m²`, so `L = B ≈ 2.35 m`; adopt 2.4 × 2.4 m.
- `pu = 1.5 × 1000 / (2.4 × 2.4) = 260 kN/m²`.
- Cantilever projection `= (2.4 − 0.4)/2 = 1.0 m`; `Mu = 260 × 2.4 × 1.0²/2 = 312 kNm`.
- Depth from punching shear is usually the governing check; `d ≈ 400 mm` is a typical first trial for this load.

## Modelling and design of a framed structure in software
The syllabus suggests a two-storey structure with three rooms on the ground and first floors.
- **Workflow:** define grids and storeys → model columns, beams, slabs → assign materials → apply dead, live and (if required) wind/seismic loads → analyse → design RCC members → inspect reinforcement and detailing drawings.
- **Modelling checks:** units, support conditions (fixed at foundation), beam-slab continuity, and load transfer from slab to beams to columns.
- **Design checks:** verify a few members by hand (a slab and a beam) against the software output - codes such as IS 456 are used inside the software.
- **Exam tip:** describe the workflow and the checks you would perform; marks are for understanding, not for software screenshots.

## Quick self-check
1. Why is footing area computed with service load? - Because bearing capacity is a serviceability-type soil limit.
2. Which shear check usually governs the depth of an isolated footing? - Punching (two-way) shear.
3. Where is the critical section for bending in a footing? - At the face of the column.
