# Design of Steel Structures (CE401) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats compression members: their behaviour and failure modes, effective length and slenderness, column formulas and curves, the design of solid and built-up (laced and battened) columns, and the design of column bases - slab bases and gusset bases.

## Types of compression members and sections
Compression members include columns, struts, truss web members, bracing and chord members. Sections used: I-sections, channels, angles, hollow sections, and built-up sections (two channels/angles laced or battened).

Key points: the section should be compact, with as much material as possible away from the axis to maximise the radius of gyration; hollow sections are especially efficient; wide-flange sections are preferred for columns because I_yy is relatively large.

## Behaviour and types of failure
A compression member may fail by:
- **Yielding** (short, stocky members),
- **Flexural buckling** (Euler buckling about the weak axis),
- **Local buckling** of plate elements,
- **Torsional or lateral-torsional buckling** (thin-walled, open sections).

Key points: actual members have initial crookedness, residual stresses and eccentricity, so their strength lies below the ideal Euler load; residual stresses cause early yielding at the plate edges and explain the column curves.

## Effective length and slenderness ratio
Effective length L_eff = K L, where K depends on end conditions: K = 1.0 (pinned-pinned), 0.5 (fixed-fixed), 0.7 (fixed-pinned), 2.0 (fixed-free/cantilever). Slenderness λ = L_eff/r_min; the buckling class depends on the section type (a, b, c, d in IS 800).

Key points: the design is always governed by the weaker axis (r_min); the effective length may be reduced by bracing in one or both planes.

## Column formula and column curves
IS 800 uses the Perry-Robertson-type formulation with an imperfection factor:

- Elastic Euler load P_cr = π² E I/L² (buckling load).
- Design compressive strength P_d = A_g f_cd, with f_cd = f_y/γ_m0 for λ ≤ 0.2, else f_cd = [f_y/γ_m0]/[φ + √(φ² − λ²)] with φ = 0.5[1 + α(λ − 0.2) + λ²], λ = √(f_y λ²/(π²E)) (non-dimensional slenderness), and α the imperfection factor (e.g. 0.34 for buckling class b).

The column curves a to d correspond to different cross-sections and α values; the class reflects how much residual stress and imperfection the shape suffers.

Key points: higher slenderness → elastic Euler behaviour; lower slenderness → yield-dominated; the curves are empirical fits to test data.

**Exam tip:** compute the non-dimensional slenderness and the stress reduction factor step by step - the formula chain is easy to get wrong under exam pressure.

## Design of solid columns
Procedure: estimate the load, choose a trial section, compute A and r_min, find λ = KL/r_min, select the buckling curve (class), obtain f_cd from the design table/formula, check P_d = f_cd A ≥ P_u; also check the section for local buckling (width-to-thickness limits) and design the end connections.

Key points: iterate (choose-trial-check) as needed; wide-flange sections with bigger r_min reduce the size.

## Design of built-up columns - laced and battened
Built-up columns use laced systems (diagonals + horizontal tie plates) or battened systems (end plates connected by battens) to make a composite member.

Design considerations: the most unfavourable of the laced/battened system's local buckling governs; IS 800 uses an equivalent slenderness parameter: λ_E = √(λ² + λ_m²) where λ_m reflects the local buckling of the sub-member between lacing nodes. Lacing members must resist transverse shear of 2.5% of the axial load (plus any external shear); battens resist shear plus the moments from the discontinuity of the battened system.

Key points: lacing is stiffer/more efficient than batting; battens are easier to fabricate; both must be checked for shear and end tie requirements.

**Exam tip:** the "design a laced column" question usually expects the equivalent slenderness, lacing member design for 2.5% shear, and a tie-plate check.

## Design of column bases - slab base and gusset base
Column bases distribute the column load over the concrete foundation.

**Slab base:** a flat plate welded to the column end; design of the plate for bending under the bearing pressure (critical section at the column face; thickness t = √(3w/σ_b) type expressions from IS 800 design formulas), weld the column to the plate, and anchor bolts hold it down.

**Gusset base:** angles plus a gusset plate welded to the column and bolted to the foundation; used for heavier loads.

Bearing pressure = P/A_plate ≤ 0.45 f_ck (for the concrete). Also check concrete bearing and the weld/bolt capacity.

Key points: plate area is governed by concrete bearing strength; plate thickness by bending under the base pressure; the base transfers load from steel to concrete.

**Exam tip:** slab base design - area from bearing, thickness from bending moment at the column face - is a standard numerical question.

## Quick self-check
1. What is the effective length factor for a fixed-pinned column? - K = 0.7.
2. Which axis governs the design of a compression member? - The weaker axis (minimum radius of gyration).
3. What are the two main types of column base? - Slab base and gusset base.
