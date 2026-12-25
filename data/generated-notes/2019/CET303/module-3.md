# Design of Concrete Structures (CET303) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers serviceability checks and compression members (columns): definitions, failure modes, and the design of short columns under axial load with uniaxial or biaxial bending. Interaction-diagram-based numerical problems are the core skill.

## Limit state of serviceability
The structure must remain usable at working loads; IS 456 gives the provisions.
- **Deflection (Cl 23.2):** span/depth ratios (e.g. 7 for cantilever, 20 simply supported, 26 continuous for beams; 25/30/35 for slabs) modified by a factor depending on `Ast` provided/required and a factor for flanged sections. For spans over 10 m, the ratio is multiplied by 10/span.
- **Cracking (Cl 35):** crack width is controlled indirectly by spacing rules - bar spacing for main steel is `≤ 3d` or 300 mm (whichever smaller).
- **Exam tip:** these are usually "state the IS provisions" questions; write the clause and the numerical limits.

## Compression members - definitions and classifications
- **Column:** a compression member where the height exceeds three times the lateral dimension (otherwise it is a pedestal/wall).
- Classification by slenderness: **short** when `leff/least lateral dimension ≤ 12`, otherwise **slender**.
- By reinforcement/lateral ties: tied columns, spiral columns, composite columns.
- By loading: axially loaded, uniaxially bent, biaxially bent.
- **Modes of failure:** compression failure (concrete crushing), tension failure (steel yielding), and buckling of slender columns.

## Analysis of short compression members
- Axial load capacity: `Pu = 0.4 fck Ac + 0.67 fy Asc` for columns with lateral ties (IS 456 Cl 39.3); `Ac = Ag − Asc`.
- With minimum eccentricity, `Pu` is reduced by `e = max(20 mm, l/500 + D/30)` (Cl 25.4).
- **Uniaxial bending:** use the interaction diagram (SP 16 charts) - a point `(Pu, Mu)` inside the curve is safe.
- **Biaxial bending (Cl 39.6):** `(Mux/Mux1)^αn + (Muy/Muy1)^αn ≤ 1`, where `Puz = 0.45 fck Ac + 0.75 fy Asc` and `αn = 1.0` for `Pu/Puz ≤ 0.2`, `2.0` for `≥ 0.8`, linearly interpolated in between.

## Design of short columns
Steps for a column under axial load with uniaxial/biaxial bending:
1. Estimate the load and moment (factored), including minimum eccentricity.
2. Assume a section `b × D` and percentage of steel `p` (0.8% to 6%, at most 4% at laps).
3. Compute `Pu` and `Mu`, then select the SP 16 chart for the grade of steel and `d'/D`.
4. Read `p` from the chart; verify `(Mux/Mux1)^αn + (Muy/Muy1)^αn ≤ 1` for biaxial bending.
5. Provide longitudinal bars (minimum 4, diameter ≥ 12 mm) and lateral ties (`φ ≥ 5 mm` and `φ/4`, spacing ≤ 300 mm or least dimension or 16φ of main bar).
- **Exam tip:** for biaxial problems, compute `Puz` and `αn` first - examiners award marks for those two steps even if the chart reading is approximate.

## Quick self-check
1. When is a column treated as short? - When `leff/least lateral dimension ≤ 12`.
2. What is `Puz`? - The pure axial load capacity: `0.45 fck Ac + 0.75 fy Asc`.
3. What is the maximum spacing of lateral ties? - The least of 300 mm, the least column dimension, and 16 times the smallest main bar diameter.
