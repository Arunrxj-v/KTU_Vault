# DESIGN OF STEEL STRUCTURES (CET401) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 1 lays the foundation of steel design: the properties and shapes of structural steel, the loads that act and how they are combined, the limit-state philosophy of IS 800, and the design of bolted and welded connections including bearing, friction and bracket connections.

## Steel as a structural material
- Properties: high strength-to-weight ratio, ductility, toughness, uniform quality, speed of construction and recyclability; drawbacks are corrosion, fire protection needs, buckling of slender members and fatigue.
- Stress-strain behaviour: proportional limit, yield plateau, strain hardening and ultimate strength. Common grades are E250, E350, E410 and E450 (fy = 250-450 MPa).
- Sections: I-beams (ISMB/ISLB), columns (ISSC/ISHB), channels, angles, tees, tubes (RHS/SHS/CHS), plates and flats.
**Exam tip:** Yield strength fy and ultimate fu, with the partial safety factors γm, drive every IS 800 strength equation.

## Loads, combinations and limit-state design
Loads: dead (DL), live (LL), wind (WL), seismic (EL), snow and construction loads; loads per IS 875 and seismic per IS 1893.
Limit-state combinations (IS 800): 1.5(DL+LL); 1.2(DL+LL±WL/EL); 0.9DL ± 1.5WL/EL.

Two limit states are checked:
- **Ultimate limit state** (collapse, buckling, fatigue): strength under factored loads.
- **Serviceability limit state** (deflection, vibration, durability): working loads against limits (e.g. L/180-250 for beams, L/60 for cantilevers).

Partial safety factors: γf for loads and γm for material resistance; design strength uses fy/γm0 for yielding and fu/γm1 for ultimate.
**Exam tip:** Always state the load combination and check both limit states in a design answer.

## Bolted connections
- Bolt types: ordinary (black), high-strength friction grip (HSFG), turned and fitted; clearance holes.
- Advantages: quick, no special skill, easy assembly. Disadvantages: section weakening by holes, slip in bearing, fatigue sensitivity.

Modes of failure: bolt shear, bearing (crushing) of plate or bolt, bolt tension, block shear/edge tearing, and combined tension-shear.

Design of bearing-type connection (IS 800):
- Shear capacity per bolt: `V_dsb = (f_yb/√3)(n_n A_nb)/γ_mb` with γmb = 1.25.
- Bearing capacity: `V_dpb = 2.5 k_b d t f_u / γ_mb`.
- Tension capacity: `T_db = 0.90 f_ub A_nb / γ_mb` (limited by yielding of the gross section).
- Detailing: minimum pitch 2.5d, edge distance about 1.5-2d, maximum pitch limited (e.g. 32t or 300 mm).

Friction (HSFG) connection: slip resistance `V_dsf = μ_f n_e γ_h F_o / γ_mf`, where F_o is pre-tension, μf ≈ 0.5 and γmf = 1.1 for slip at serviceability. It is used where slip must be prevented (fatigue, vibration).

Prying forces: in tee or bracket connections, bolt elongation and plate flexure generate extra tension beyond the applied load, so design must allow for it.

Bracket connection: an eccentric load produces moment and shear; bolts are checked in combined shear and tension, or a weld is designed for the resultant (M = P·e by the elastic method).

## Quick self-check
1. Why is HSFG preferred in fatigue-prone connections? - It transmits load by friction rather than bearing, avoiding slip and hole stress concentration.
2. Name three modes of failure of a bolted joint. - Bolt shear, plate bearing and block shear/tearing.
3. What is the design shear strength of a bolt? - Vdsb = fyb·(A_nb·n_n)/(√3·γmb).
