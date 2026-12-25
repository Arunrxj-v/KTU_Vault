# Manufacturing Process (PBMRT404) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Machining removes material as chips using a sharp tool. This module covers the mechanics of cutting (angles, chip formation, tool life, machinability), the main machine tools - lathe, milling, drilling, shaping, planing, slotting and grinding - and finishes with numerical control and micromachining.

## Orthogonal and oblique cutting
- **Orthogonal cutting** - the cutting edge is perpendicular to the cutting velocity; the analysis is two-dimensional and simplest (rake angle, shear angle, chip thickness).
- **Oblique cutting** - the cutting edge is inclined at an angle to the velocity; chips flow sideways and the edge is longer, spreading the load. Real turning and milling are oblique.

**Angles:** rake angle (back rake and side rake) is measured from the tool face; the clearance angle prevents rubbing on the machined surface; wedge angle is between face and flank; the cutting-edge angle sets the edge orientation. Shear angle phi satisfies tan phi = r cos alpha / (1 - r sin alpha), where r is the chip thickness ratio.

## Types of chip
- **Continuous** - ductile material, low friction, good finish.
- **Continuous with built-up edge (BUE)** - work material welds to the edge and periodically breaks away, roughening the surface.
- **Discontinuous** - brittle material or very low speed, giving segments.
- **Serrated/segmental** - periodic shear localisation, common in titanium and hardened steels.

## Tool life and machinability
**Taylor's tool life equation:** V T^n = C, where V is cutting speed, T tool life, n and C constants (n ~ 0.1-0.15 for HSS, ~0.2-0.4 for carbide, higher for ceramics). Doubling speed cuts life sharply - the constant n controls how sharp.

**Machinability** is judged by tool life, cutting force, surface finish and chip form. It improves with suitable hardness/ductility balance, machinability additives (sulphur, lead), a rigid setup and correct cutting fluid.

## Lathe, milling and drilling
**Lathe** - the work rotates against a single-point tool. Operations: turning, facing, taper turning (compound rest, tailstock offset, taper attachment), thread cutting (lead screw and half-nut), knurling, boring, drilling. Tool holders clamp inserts (carbide, ceramic, CBN, diamond). Work holding: three-jaw chuck (self-centring), four-jaw (independent), collets, face plate, between centres, steady and follower rests.

**Milling** - the tool rotates and the work feeds. Peripheral (slab) milling cuts with the periphery; face milling with the end and periphery. Up-milling climbs against the feed (thin chips at start); down-milling cuts with the feed (better finish). Machines: horizontal, vertical and universal. Cutters: slab, side, end, face, slitting saw, form. **Simple indexing** on a dividing head: index crank turns = 40 / N, where N is the number of divisions.

**Drilling** - a rotating twist drill produces a hole; related operations are reaming, boring, counterboring, countersinking and tapping.

**Shaping, planing, slotting** - Shaper: tool reciprocates over a stationary work; Planer: work reciprocates under a stationary tool (heavy work); Slotter: vertical reciprocation for internal keyways.

**Grinding** - abrasive machining for finish and hardness. Surface, cylindrical, internal, centreless and tool-and-cutter grinding; abrasives include aluminium oxide (steels) and silicon carbide (cast iron, carbides), bonded vitrified, resinoid or rubber.

## NC, CNC and micromachining
**NC** machines execute a tape-coded program; **CNC** uses a dedicated computer, allowing editing, canned cycles and closed-loop feedback (from encoders) versus open loop (stepper motors). Programming may be absolute (G90) or incremental (G91).

**Micromachining** produces features in micro to sub-micrometre range: micro-milling, laser and EDM micro-machining, LIGA and photolithography-based processes for MEMS.

**Exam tip:** Write Taylor's equation with the meaning of n and C - it is often asked.

## Quick self-check
1. Why is a clearance angle needed? - To stop the flank rubbing on the machined surface.
2. What does a high n in Taylor's equation mean? - Tool life falls more steeply with speed.
3. Index crank turns for 20 divisions with a 40:1 head? - 40/20 = 2 turns.
