# Machine Tools and Metrology (MET307) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers metal cutting and the basic machine tools: cutting-tool geometry and materials, chip formation, Merchant's force analysis, tool wear, life and economics, then lathes and shaping, planing and slotting machines.

## Machining and basic machine tools
Machining is a subtractive process in which a sharp-edged tool removes material as chips. The basic machine tools are the lathe, drilling machine, milling machine, shaper, planer, slotter and grinder. Each provides relative cutting motion: in a lathe the work rotates and the tool translates; in a shaper the tool reciprocates while the work feeds; in a drill the tool rotates and feeds axially.

## Cutting tools, geometry and materials
A single-point tool has a face, flank, nose and cutting edge. Key angles are rake, clearance (relief), end-cutting-edge angle and nose radius, defined in the tool-in-hand and tool-in-use systems. Positive rake lowers cutting force but weakens the edge; negative rake strengthens it for interrupted cuts. Tool materials must resist wear, heat and shock; in increasing hot hardness: high-carbon steel, HSS, cemented carbide, coated carbide, ceramic, CBN and diamond. **Exam tip:** match the tool material to the work material - HSS for general work, carbide for production speeds, diamond only for non-ferrous materials.

## Mechanics of chip formation
Orthogonal cutting (two-dimensional) assumes the cutting edge is perpendicular to the cutting velocity; oblique cutting has the edge inclined, giving three-dimensional chip flow. The chip thickness ratio is r = t1/t2 (uncut/actual chip thickness). From the velocity diagram:
- tan φ = r cos α / (1 − r sin α)
- Shear strain γ = cot φ + tan(φ − α)
- Vs = V cos α / cos(φ − α), Vc = V sin φ / cos(φ − α)

Chips may be continuous, discontinuous, continuous with a built-up edge, or serrated. A built-up edge is work material welded to the edge that breaks away periodically, worsening surface finish.

## Merchant's analysis and cutting power
Merchant's force circle resolves the resultant force R into components on the tool (Fc, Ft), the shear plane (Fs, Ns) and the rake face (F, N):
- Fs = Fc cos φ − Ft sin φ; Ns = Fc sin φ + Ft cos φ
- F = Fc sin α + Ft cos α; N = Fc cos α − Ft sin α
- μ = tan β = F/N; τs = Fs/As, with shear-plane area As = b t1 / sin φ
- Fc = R cos(β − α), Ft = R sin(β − α)

Merchant's shear-angle relation is 2φ + β − α = π/2. Cutting power is P = Fc·V. **Exam tip:** numericals usually give Fc, Ft and α and ask for φ, μ, τs and power - draw the circle first.

## Tool life, wear and machining economics
Common failure modes are flank wear, crater wear, notch wear and chipping. Tool life follows Taylor's equation VT^n = C, where V is cutting speed, T tool life, n an exponent (about 0.1-0.15 for HSS, 0.2-0.4 for carbide) and C a constant. Machining economics balances tool cost against machining time: the minimum-cost and maximum-production-rate speeds are the standard optima.

## Lathe and shaping machines
A lathe has a bed, headstock, tailstock, carriage (saddle, cross-slide, compound rest, tool post) and feed mechanism. Operations include turning, facing, taper turning, threading, drilling, boring, knurling and parting. Turning time is t = L/(fN), with L = length + approach, f feed per revolution and N spindle speed. Shapers, planers and slotters are reciprocating machines: shapers cut horizontally while the table feeds, planers move the work past a stationary tool, and slotters cut vertically for internal keyways and splines.

## Quick self-check
1. What is the difference between orthogonal and oblique cutting? - Orthogonal is 2-D with the edge perpendicular to the cutting velocity; oblique has the edge inclined, producing 3-D chip flow.
2. State Taylor's tool-life equation. - VT^n = C.
3. How is turning time calculated? - t = L/(fN), with L = length + approach.
