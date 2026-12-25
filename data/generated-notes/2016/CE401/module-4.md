# Design of Steel Structures (CE401) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers flexural members - beam sections, flexural strength and lateral stability, including laterally supported and unsupported beams - and then roof trusses: their types, design loads and combinations, wind-load assessment, and the design of an I-section purlin.

## Types of beam sections
Rolled I-sections, channels, angles, hollow sections and plated girders. Selection depends on span, load, lateral restraint, and the section's plastic modulus Z_p (for plastic design) or elastic modulus Z_e.

Key points: the section classification (plastic, compact, semi-compact, slender) depends on the width-to-thickness ratios of the flange and web and on the axis of bending.

## Flexural strength and lateral stability of beams
The design bending strength (IS 800):

M_d = β_b Z_p f_y/γ_m0 for laterally supported (or laterally restrained) beams, with β_b accounting for the section class: β_b = 1.0 for plastic/compact sections, Z_e/Z_p for semi-compact.

Check shear: V_d = A_v f_yw/(√3 γ_m0); check deflection against the serviceability limit (e.g. span/250 or /360).

Key points: a beam can also fail in shear, local buckling, web crippling or deflection - the moment check alone is not sufficient.

## Laterally supported beams
If the compression flange is restrained against lateral displacement and twist at intervals short enough, the beam yields fully in bending: M_d = β_b Z_p f_y/γ_m0.

Key points: restraint is provided by floor slabs, purlins or bracing; check the restraint spacing against the plastic/compact limits.

## Laterally unsupported beams - lateral-torsional buckling
When the compression flange is free to buckle sideways, lateral-torsional buckling (LTB) may govern:

M_d = χ_LT β_b Z_p f_y/γ_m0

with χ_LT = 1/[φ_LT + √(φ_LT² − λ_LT²)] ≤ 1.0, φ_LT = 0.5[1 + α_LT(λ_LT − 0.2) + λ_LT²], λ_LT = √(β_b Z_p f_y/M_cr), and the elastic critical moment M_cr = (π²EI_yy/L²)·√(I_w/I_yy + L²GI_t/(π²EI_yy)) for the standard case.

Key points: LTB strength falls as the unbraced length rises; warping and torsion constant (I_w, I_t) matter; hollow or stocky sections are less susceptible.

**Exam tip:** the LTB check with its chain λ_LT → φ_LT → χ_LT is the most examination-heavy beam calculation - practise it.

## Design of laterally supported and unsupported beams
Procedure: estimate loads and factored moments; choose a section; classify it; check bending strength (with or without LTB); check shear, web bearing/crippling, and deflection; check connections.

Key points: stiffeners are needed when the web is slender under shear or concentrated loads; torsion must be avoided or accounted for.

## Roof trusses - types
Common industrial shed trusses: Pratt, Howe, Fink, Warren and fan types; pitched or flat. The truss spans between columns/walls with purlins carrying the roof sheeting.

Key points: the truss is analysed as a pin-jointed plane frame; the top chord is in compression, the bottom chord in tension, and web members transfer the load; open-web trusses suit large spans.

## Design loads and load combinations for roof trusses
Roof loads: dead (sheeting, purlins, truss self-weight), live (imposed, typically 0.75 kN/m² for roofs, reducible for large slopes per IS 875 Part 2), and wind loads (IS 875 Part 3). Combinations per IS 800: 1.5(DL + LL), 1.2(DL + LL ± WL), 1.5DL ± 1.5WL, 0.9DL ± 1.5WL.

Key points: wind can create significant uplift, reversing some member forces; the governing combination must be checked for each member; member design uses the maximum compression/tension from all combinations.

**Exam tip:** don't forget the uplift case - it changes the sign of forces in many web members.

## Assessment of wind loads
Wind pressure p_z = 0.6 V_z² (N/m² with V_z in m/s), where the design wind speed V_z = V_b k_a k_d k_c (basic speed × risk coefficient × terrain/height factor × topographic factor). The design wind pressure on a surface uses pressure coefficients C_p (internal and external), F = (C_pe − C_pd) p_z A.

Key points: roof slopes have different C_p for windward and leeward faces; internal pressure depends on openings (dominant opening factor); uplift on roofs is common.

**Exam tip:** be able to compute V_z, p_z and the net pressure on the roof - a standard routine.

## Design of I-section purlin
Purlins span between trusses and carry roof sheeting; they are designed as beams. Loads: dead + live/wind acting normal to the roof slope, plus the component along the slope (carried by sag rods or by the major/minor axis bending of the section).

Design checks: biaxial bending (M_z/Z_z + M_y/Z_y ≤ 1 type interaction, or IS 800's combined check), shear, deflection (often span/150 under live load), and LTB (purlins are usually restrained by the sheeting in one direction only). The purlin spacing sets the sheeting span.

Key points: the slope component causes minor-axis bending - sag rods at mid-span reduce it; the sheeting provides restraint to the top flange; wind uplift reverses the loading.

**Exam tip:** the biaxial bending check for a purlin (with and without sag rods) is a classic 9-mark numerical.

## Quick self-check
1. Write the design bending strength for a laterally supported beam. - M_d = β_b Z_p f_y/γ_m0 (β_b = 1.0 for plastic/compact sections).
2. What causes lateral-torsional buckling? - Compression-flange buckling sideways combined with twisting when the beam is unrestrained.
3. How is design wind pressure computed? - p_z = 0.6 V_z², with V_z = V_b k_a k_d k_c, then net pressure = (C_pe − C_pd) p_z.
