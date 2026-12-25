# DESIGN OF STEEL STRUCTURES (CET401) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 2 completes the connection topic with welded joints - fillet and butt welds, effective areas and the design of axially loaded and bracket connections - and then applies connections to tension members: net area, shear lag, slenderness limits and the use of lug angles.

## Welds: specifications and effective area
- **Butt weld:** full penetration; effective throat equals plate thickness; effective length is the actual length (end returns ignored).
- **Fillet weld:** size is the leg size; effective throat = 0.7 × size; effective length = weld length − 2 × size for each straight run end.
- Design strength of a fillet weld: `f_wd = f_u/(√3 γ_mw)`, with γmw = 1.25 for shop welds and 1.50 for site welds; strength per unit length = 0.7 s × f_wd.
- Minimum size depends on plate thickness (about 3 mm for plates up to 10 mm, increasing for thicker plates); maximum size is limited by the thinner plate edge thickness.
**Exam tip:** Fillet weld strength always uses throat = 0.7 × leg size; forgetting this is the classic exam mistake.

## Butt and fillet connections; axially loaded connections
- Butt welds: full-penetration butt welds are treated as equal to the parent metal; partial penetration uses an effective throat.
- Angle to gusset: weld lengths are distributed in proportion to the centroid distances, not simply equally, so the weld group balances the load about the angle centroid.
- Plate-to-plate: fillet welds on one or both sides; length checked for the axial force.
- Bracket connection: an eccentric load gives shear P and moment M = P·e on the weld group; combine the stresses vectorially - `maximum resultant = sqrt(shear² + moment²)` - and keep it below fwd.

## Tension members
- Types of sections: angles, tees, channels, I-sections, flat plates, rods and tubes.
- Modes of failure: gross-section yielding, net-section rupture, block shear, and bolt or weld failure; excessive elongation matters in serviceability.
- Slenderness ratio limits: aim for L/r ≤ 400 for main tension members (and lower limits for members in brittle-failure situations), per IS 800 usage limits.
- Net area: `A_n = A_g − Σ (hole diameter × t)`, with hole diameter = bolt diameter + clearance (about 2 mm).
- Shear lag: when only part of the cross-section is connected, stress lags in the unconnected parts. IS 800 uses an effective net area with a shear-lag factor - for an angle connected by one leg, the effective area combines the connected net area and a fraction of the outstanding gross area (β depends on the connection length and width). A shorter connection increases shear lag.
- Design strength (limit state):

  `T_dg = A_g f_y / γ_m0` (yielding)

  `T_dn = 0.9 A_n f_u / γ_m1` (rupture)

  plus block shear strength as per IS 800.

**Exam tip:** The design strength of a tension member is the minimum of yielding, rupture and block shear.

## Connections in tension members and lug angles
- End connections use bolts or welds; for angles, at least two bolts per line; the gusset plate is designed for the member force.
- **Lug angles:** a short angle welded/bolted to the gusset and to the outstanding leg of the main angle. It reduces the unsupported length and shares force, improving net-area efficiency for single-angle tension members.
**Exam tip:** Lug angles improve shear-lag behaviour by engaging the outstanding leg.

## Quick self-check
1. What is the effective throat of a fillet weld with 6 mm leg size? - 0.7 × 6 = 4.2 mm.
2. List the three strength limit states of a tension member. - Gross yielding, net-section rupture and block shear.
3. What causes shear lag? - Part of the cross-section being unconnected, so the connected part carries stress before the rest catches up.
