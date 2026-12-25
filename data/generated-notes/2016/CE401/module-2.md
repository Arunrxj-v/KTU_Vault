# Design of Steel Structures (CE401) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module continues with welded connections - specifications, effective area, fillet and butt welds, axially loaded connections for plates and truss members, and bracket connections - and then treats tension members: section types, failure modes, slenderness, net area and shear lag, design and connection details including lug angles.

## Welds - specifications and effective area
A fillet weld joins two faces meeting at an angle; the effective throat is 0.7 × size of weld (for 45° equal legs), and the effective length is the actual length minus end returns or craters. A butt weld joins members end to end - its effective area is the thickness times the effective length (full penetration gives full strength with weld quality determining the allowable stress).

IS 800 specifications: minimum weld size depends on the thicker plate (to prevent cracking, e.g. 3 mm for t ≤ 10 mm, 5 mm for 10-20 mm); maximum size = t − 1.5 mm for plates over 10 mm; minimum effective length = 4 × weld size (otherwise the weld is not counted); end returns of 2 × size are provided.

Key points: weld strength is calculated on the throat area; fillet weld shear strength f_wd = f_uw/(√3 γ_mw) where f_uw is ultimate strength of the weld.

**Exam tip:** remember the effective length rule "4 × size else zero" - examiners test it.

## Fillet and butt connections
Fillet welds are classified as side (longitudinal), end (transverse), combined and inclined. Butt welds are single/double V, U, J or square. Design of a fillet weld: capacity = throat × length × design strength, with the throat = 0.7 s.

Key points: transverse (end) fillet welds are stronger than longitudinal ones; the design force on a weld group is distributed according to the stiffness of each weld segment; eccentric weld groups use polar moment of inertia for torsional shear.

## Axially loaded connections for plate and angle truss members

For a plate carrying an axial load P connected by two side fillet welds of length L each (double weld): P = 2 × 0.7 s L f_wd. For an angle member (unequal legs), the weld lengths are proportioned to the centroid distances: the weld along the connected leg takes more load, i.e. L₁/L₂ = (distance of centroid from leg 2)/(distance from leg 1), so welds are balanced about the centroid.

Key points: balancing welds about the centroid avoids eccentric moments; for single-angle members the connected leg weld must carry the larger share; check minimum and maximum weld sizes and lengths.

**Exam tip:** "design the welded connection for an ISA angle" is a frequent full question - practise the centroid-proportional distribution.

## Design of bracket connections (welded)
A bracket carrying an eccentric load P at distance e from the weld group is designed for:
- direct shear stress = P/A_weld,
- moment stress = M c/I_weld (bending about the weld group's axis) or M r/J for torsion in the plane of the weld.

The resultant at the critical point = √(σ_direct² + σ_moment² + 2·...) by vector addition; require resultant ≤ f_wd.

Key points: welds are treated as lines (unit thickness) when computing geometric properties; the critical point is usually farthest from the centroid; for out-of-plane eccentricity use section modulus, for in-plane use the polar moment.

## Tension members - types of sections
Tension members include rods and cables, single and double angles, channels, I-sections, flats and hollow sections. They appear in truss chords, bracing, hangers and tie rods. Selection depends on connection simplicity, net-area efficiency, and stiffness requirements.

Key points: angles are efficient for single-plane connections; hollow sections are efficient in compression and torsion; threads reduce the net area of rods.

## Modes of failure of tension members
Tension members may fail by:
1. **Gross-section yielding** (excessive elongation),
2. **Net-section rupture** at bolt holes,
3. **Block shear** (a combination of shear yielding/rupture and tension rupture),
4. **Bolt bearing/tearing** at the connection,
5. **Slenderness / fatigue** in special cases.

Design tensile strength T_d = min(A_g f_y/γ_m0, 0.9 A_nc f_u/γ_m1 + β A_go f_y/γ_m0), with the block-shear check T_db = A_vg f_y/(√3 γ_m0) + 0.9 A_tn f_u/γ_m1.

Key points: yielding on gross area controls serviceability, rupture of net area controls ultimate strength; the block shear term includes a factor β.

**Exam tip:** reproduce the block-shear formula correctly - it is the most commonly missed term.

## Slenderness ratio
λ = L_eff/r, where L_eff is the effective length and r the radius of gyration. For tension members IS 800 caps λ at 400 (general), 350 for members in which stress reversal may occur, 180 for compression in the pre-tensioned case (and 250 for tension members in a seismic zone occasionally). It prevents sag and vibration rather than strength failure.

Key points: slenderness in tension is a serviceability/stability check, not a strength one.

## Net area
Net area = gross area minus bolt holes: A_net = A_gross − Σ (hole diameter × thickness), with hole diameter = bolt diameter + 2 mm (clearance). For diagonal/when the chain of holes zig-zags, the net area is the least of all possible chains: A_net = A_gross − Σ(n − 1)t·d + Σ(s²/4g)·t for staggered holes.

Key points: the critical chain is the one giving the minimum net area; in angles the deduction depends on whether the hole is in the connected or outstanding leg.

## Shear lag
Shear lag occurs when not the whole cross-section is directly connected - strain lags in the unconnected parts, so the effective net area is reduced. It is accounted for by the factor: A_eff = A_nc + β A_go, with β = 1.4 − 0.076 (w/t)(f_y/f_u)(b_s/L) ≤ (f_u γ_m0)/(f_y γ_m1) ≥ 0.7, where w is the outstand, b_s and L describe the shear plane.

Key points: shear lag matters most for short, wide connections; it is why angles with a single connected leg are less efficient.

**Exam tip:** state the shear-lag formula with the limits on β - a common 3-mark item.

## Design of tension members and use of lug angles
Design procedure: choose a section, compute gross and net areas (critical chain), check yielding and rupture plus block shear, check slenderness, and design the end connection (bolted/welded). Lug angles - small angles attached to the outstanding leg - allow additional bolts on a single angle and reduce the effective eccentricity and the required length of connection, improving the net-area utilisation.

Key points: lug angles transmit load from the outstanding leg to the gusset; they improve the shear-lag situation by increasing the connected perimeter.

## Quick self-check
1. What is the effective throat of a fillet weld? - 0.7 times the weld size.
2. List four modes of failure of a tension member. - Gross yielding, net-section rupture, block shear and bolt bearing/tearing.
3. How is the net area of a staggered hole chain computed? - Deduct holes and add s²/4g terms for each stagger, taking the minimum chain.

