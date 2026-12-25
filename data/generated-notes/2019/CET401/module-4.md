# DESIGN OF STEEL STRUCTURES (CET401) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 4 applies design to flexural members and roof structures: beam behaviour, flexural strength and lateral-torsional buckling, design of laterally supported and unsupported beams, and the analysis and design of roof trusses and purlins including wind loads.

## Types of beam sections and flexural strength
- Sections: rolled I-beams, channels, built-up plate girders and tubes; classified as compact, semi-compact or slender by width/thickness limits.
- Flexural strength (IS 800): `M_d = β_b Z_p f_y / γ_m0` for compact sections, limited by lateral-torsional buckling when the beam is laterally unsupported; the elastic section modulus is used for serviceability.
- Plastic moment `M_p = f_y Z_p`; shape factor = `Z_p/Z_e` (about 1.14 for I-sections).
- Shear strength: `V_d = A_v f_y/(√3 γ_m0)`, with A_v the shear area.
- Serviceability: deflection limits (e.g. L/180-250 for beams, L/60 for cantilevers under working loads).

## Lateral stability and design of beams
- **Lateral-torsional buckling (LTB):** a beam bent in its stiffer plane tends to twist sideways if the compression flange is unsupported.
- Lateral restraint comes from slabs, purlins and bracings; the unsupported length L and the warping and torsion constants govern the lateral buckling moment M_cr.
- IS 800: `M_cr` is computed from `π² E I_y / L_lt²` plus the torsion term `G I_t`, then `M_d = β_b Z_p f_bd`, with `f_bd = χ_LT f_y/γ_m0` and `χ_LT` from `λ_LT = sqrt(f_y/f_cr,b)`.
- Design checks: bending, shear, web bearing, LTB and deflection.
**Exam tip:** For unsupported beams always check LTB; for supported beams the plastic/elastic moment check governs.

## Roof trusses
- Types: pitched (Fink, Pratt, Howe, fan, king post, queen post), north-light, saw-tooth, lattice, tubular and open-web.
- Loads: dead (sheeting, purlins, truss self-weight), live/erection (per IS 875), wind (IS 875 Part 3) and sometimes snow.
- Load combinations: DL+LL; DL+WL; DL+LL+WL with wind reversal considered - the critical case can be uplift.
- Wind load: `p_z = 0.6 V_z²` (N/m²) with `V_z = V_b k1 k2 k3 k4`; design pressure on the roof = `p_z (C_pe − C_pi)`, using external and internal pressure coefficients from the IS 875 tables (pressure or suction depending on roof angle).
- Members: top chord (compression), bottom chord (tension), diagonals (reversal under wind) and purlins (beams between trusses).
**Exam tip:** Under wind uplift the chord forces can reverse sign - design for the critical combination, not just DL+LL.

## Design of an I-section purlin
- A purlin spans between trusses, carries sheeting loads and bends biaxially (load normal to the roof plus wind); sag rods reduce the minor-axis span.
- Loads: sheeting + purlin self-weight + live + wind, per unit area projected on the roof.
- Checks: biaxial bending interaction `M_z/M_dz + M_y/M_dy ≤ 1`, shear, LTB (restrained by sheeting in its plane) and deflection (typically L/180, or as the code requires for sheeting).
- Selection is by trial: pick an ISMB/ISMC or light-gauge Z/C section, compute loads, check the interaction and revise.
**Exam tip:** Show the load diagram, the biaxial moment interaction and the deflection check - that structure earns the marks.

## Quick self-check
1. What causes lateral-torsional buckling? - Compression-flange buckling sideways accompanied by twisting when the beam is laterally unrestrained.
2. State the wind pressure formula. - p_z = 0.6 V_z² (N/m²), where V_z is the design wind speed at height z.
3. Why are sag rods provided in purlins? - To reduce the minor-axis span and the secondary bending of the purlin.
