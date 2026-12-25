# Design of Steel Structures (CE401) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces structural steel design: material properties, sections, loads and load combinations, and the limit state design philosophy. It then covers the fasteners and connections that hold a steel structure together - bolts and welds - including failure modes, bearing and friction connections, prying forces and bracket connections.

## Introduction to steel and steel structures
Structural steel is an alloy of iron with controlled carbon and alloying elements, widely used because of its high strength-to-weight ratio, ductility, uniformity, toughness and speed of construction.

Common structural forms: frames, trusses, industrial sheds, bridges, towers, transmission-line structures.

Key points: steel behaves ideally elastic-perfectly plastic with a long yield plateau, so limit state design can exploit plastic reserve; corrosion and fire protection are its main drawbacks, requiring painting or encasing.

## Properties of steel
Key mechanical properties: yield stress f_y (typically 250, 350, 410 MPa for Fe 410 grades), ultimate tensile strength f_u, modulus of elasticity E = 2 × 10⁵ MPa, Poisson's ratio ν = 0.3, coefficient of thermal expansion 12 × 10⁻⁶ /°C, shear modulus G = E/[2(1 + ν)] ≈ 0.77 × 10⁵ MPa.

Key points: ductility (elongation at fracture) allows redistribution of stress; toughness governs brittle fracture at low temperature; IS 800 classifies steels by grade and quality (e.g. Fe 410 W A).

## Structural steel sections
Rolled shapes: I-sections (ISMB/ISWB), channels (ISMC), angles (ISA), tees, flats, rounds, plus built-up sections (plated girders, laced columns) and hollow sections (tubes in rectangular/circular form).

Key points: the section properties A, I_xx, I_yy, Z (plastic and elastic section modulus), r (radius of gyration) drive design; hot-rolled sections have residual stresses from uneven cooling, which affect buckling; section classification (plastic, compact, semi-compact, slender) reflects how much of the cross-section yields before local buckling.

## Design loads and load combinations
Loads: dead (DL), live/imposed (LL), wind (WL), seismic (EL), snow, and erection loads, per IS 875. Limit state design uses factored combinations, e.g. 1.5(DL + LL), 1.2(DL + LL ± WL), 1.5DL ± 1.5WL, 0.9DL ± 1.5WL (and seismic equivalents).

Key points: partial safety factors differentiate load types and material uncertainty; the governing combination must be identified for every element/limit state.

**Exam tip:** remember at least the common IS 875/IS 800 combination set - questions often ask you to state them.

## Introduction to limit state design concepts
Limit state design ensures that no applicable limit state is exceeded when the structure is subject to design action combinations. Two main classes:

- **Ultimate limit states:** loss of equilibrium, rupture, fatigue, collapse, instability (strength, ductility).
- **Serviceability limit states:** deflection, vibration, durability, fire resistance.

Design requirement: γ_fk · effect of design actions ≤ design strength / γ_m0 (or γ_m1).

Key points: compares with the older working stress method (permissible stresses) - limit state design is closer to true collapse behaviour and uses partial safety factors on both loads and material.

## Type of fasteners - bolts and welds
- **Bolts:** ordinary (black) bolts, high-strength friction grip (HSFG) bolts, turned-and-fitted bolts; property classes 4.6, 8.8, 10.9.
- **Welds:** fillet welds and butt (groove) welds.

Key points: bolts suit field connections and allow dismantling; welds give rigid, continuous joints without holes (no net-section loss). HSFG bolts transmit load by friction, not bearing/shear.

## Types of simple bolted and welded connections - relative merits
Bolted connections: simple to fabricate/inspect, allow field assembly, tolerate poor fit, but reduce net area and can slip. Welded connections: stiffer, watertight, no holes, quieter, but need skilled labour, inspection (NDT), and introduce residual stresses and distortion. Failure modes (bolted): bolt shear, bearing on the plate, tearing/edge distance, tension/shear in the bolt, block shear.

## Modes of failure of bolted connections
Bolt shear (single/double), plate bearing/crushing, plate tearing at the net section, block shear (a combination of shear pull-out and tension tearing), prying action in tension, and edge-distance failures.

Design strength in shear (IS 800): V_dsb = f_ub (n_n A_nb + n_s A_sb)/(√3 γ_mb); bearing: V_dpb = 2.5 k_b d t f_u/γ_mb.

Key points: the connection is designed for the lesser of the bolt and plate capacities; block shear is checked on the plate.

**Exam tip:** writing the shear-capacity and bearing-capacity formulas with their symbols is a standard 9-mark question.

## Design of bearing type connection and friction connection
- **Bearing type:** load transfers through bolt shear plus plate bearing; check both capacities and edge distances; the bolts may slip into bearing.
- **Friction type (HSFG):** load transfers by friction between clamped plates; slip resistance V_dsf = (μ_f n_ne K_h F_0)/γ_mf, where F_0 is the pre-tension, μ_f the slip factor, K_h a hole factor, n_ne the number of effective interfaces.

Key points: friction connections are preferred for fatigue or where slip must be avoided; pre-tension is applied by torque wrench, part-turn or direct tension indicator.

## Prying forces and bracket connections
In tension connections (e.g. an angle bolted to a column), the plate flexibility causes additional prying forces: the bolt carries the applied tension plus the prying force, which is larger for thinner/flexible plates. A bracket connection (seat angle or end plate carrying an eccentric load) is designed for shear plus the moment produced by the eccentricity: M = P·e, with bolts in shear and tension.

Key points: design each bolt for the resultant (shear + tension), check the interaction, and account for prying in the tension capacity; weld brackets must be checked for combined weld stresses.

**Exam tip:** the bracket with eccentric load - computing M = Pe, then bolt forces, then interaction check - is a classic full-mark design question.

## Quick self-check
1. Name four modes of failure of a bolted connection. - Bolt shear, plate bearing, net-section tearing and block shear (also prying in tension).
2. What distinguishes an HSFG bolt from an ordinary bolt? - It is pre-tensioned, so load is transferred by friction between the clamped plates rather than by bearing.
3. Give two load combinations in limit state design. - 1.5(DL + LL) and 1.2(DL + LL ± WL).
