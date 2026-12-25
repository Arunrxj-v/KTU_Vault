# DESIGN OF STEEL STRUCTURES (CET401) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 3 deals with members in compression: how columns behave and fail, how effective length and slenderness govern strength, how the IS 800 buckling curves are applied, and how to design solid and built-up (laced/battened) columns and their bases.

## Behaviour and types of failure
- Compression members include columns, struts and truss chords.
- As load increases, a member may buckle globally (flexural, torsional or torsional-flexural) or locally (plate/component buckling); initial out-of-straightness and residual stresses reduce strength.
- Types of failure: yielding/squashing (very short members), overall buckling (Euler), local buckling, and failure of connections or end conditions.
**Exam tip:** Long columns are governed by buckling and short columns by yielding; the column curve describes the transition.

## Effective length and slenderness ratio
- Slenderness `λ = L_eff/r`, where `r = sqrt(I/A)` and `L_eff = K·L` depends on end conditions: K = 1.0 pinned-pinned, 0.5 fixed-fixed, 0.7 fixed-pinned, 2.0 cantilever.
- A lower slenderness (greater stiffness in the buckling plane) gives a higher compressive strength; both axes must be checked.
- Usage limits (IS 800): λ ≤ 180 for compression members carrying loads generally, and ≤ 250 for bracing members.

## Column formula and column curves
- Euler buckling (elastic): `P_cr = π² E I / L_eff²` or `f_cr = π² E/λ²` - valid only at high λ.
- IS 800 uses a Perry-Robertson-type imperfection formula with curves a, b, c and d for different section types:

  `f_cd = (f_y/γ_m0) / (φ + sqrt(φ² − λ_e²))`

  where `λ_e = sqrt(f_y/f_cr)` and `φ = 0.5[1 + α(λ_e − 0.2) + λ_e²]`, α being the imperfection factor (0.49 for curve a, 0.34 for curve b, 0.49 for curve c, per the code tables).
- Design compressive strength: `P_d = A_e f_cd`.
**Exam tip:** Compute λ about both axes and design for the larger λ (the weaker axis).

## Built-up columns: laced and battened
- Solid columns (rolled sections, tubes) are simple but limited in capacity.
- Built-up columns combine two or more sections (e.g. two channels back-to-back) connected by lacing or battening to act as one.
- **Lacing:** diagonal or diamond strips resist shear; they are designed for a transverse shear of 2.5% of the axial load (IS 800), and the column slenderness is modified: `λ_m = sqrt(λ² + λ_e²)`, where λ_e relates to the component length between connections.
- **Battening:** batten plates resist shear and moment; battens are designed for shear and the associated moment, and the modified slenderness accounts for batten spacing.
- Both systems must be detailed so the components act together; compressive strength uses the modified slenderness.

## Column bases
- **Slab base:** the column end is milled and bears on a base plate welded/bolted to the column, and the concrete foundation distributes the load. Bearing pressure `w = P/(B×L)` must not exceed the design bearing strength of concrete. Plate thickness comes from cantilever bending of the projection beyond the column: `M = w c²/2` per unit width and `t = sqrt(6M/f_y)`.
- **Gusset base:** used for heavy loads or when a moment is present; the column connects to a gusset plate which transfers load by welds to the base plate, giving greater stiffness and more connection length.
**Exam tip:** For a base, check concrete bearing pressure, plate bending and the weld/bolt transfer of load.

## Quick self-check
1. What is the effective length factor for a fixed-pinned column? - 0.7.
2. Why is modified slenderness used for laced columns? - Lacing flexibility reduces composite stiffness, so the column behaves as more slender than the solid assemblage.
3. When is a gusset base preferred to a slab base? - For heavy loads or significant bending moments requiring extra stiffness and connection length.
