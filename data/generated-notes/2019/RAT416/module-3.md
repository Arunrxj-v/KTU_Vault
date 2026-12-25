# DESIGN FOR MANUFACTURING AND ASSEMBLY (RAT416) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Covers the theory of locating and gauging: datum systems and degrees of freedom, computational accuracy, geometric analysis, true position theory, virtual size concepts, gasket and zero-tolerance assemblies, functional gauges and paper-layout gauging.

## Datum Systems
- A datum is a theoretically exact reference from which tolerances are measured.
- **3-2-1 principle:** six degrees of freedom (three translation, three rotation) are constrained by three points on the primary datum, two on the secondary and one on the tertiary.
- The primary datum is usually the largest or most functional face; the others constrain the remainder.
- **Grouped datum systems:** several features act together as one datum (e.g. two holes), common in gearbox and engine cases.

## Computational Accuracy
- **Translational accuracy:** how well a part is positioned linearly - derived from datum surface flatness and locator spacing.
- **Rotational accuracy:** angular error from the distance between locators: Δθ ≈ Δx / L.
- Assembly accuracy is set by datum feature variation and the fixturing principle, not only by the machine.

## Geometric Analysis
- Uses the geometry of features and datums to compute the resultant tolerance of an assembly - stacks in 2D or 3D.
- Applications: verifying that functional requirements (gap, flushness, alignment) are met before manufacture.

## True Position Theory
- True position is the theoretically exact location of a feature, defined by basic dimensions.
- **Position tolerance:** a cylindrical (or rectangular) zone centred on true position within which the feature axis must lie.
- Coordinate method: measure X/Y deviations and convert to a diametral position error: **2 × √(Δx² + Δy²)**.
- Conventional (size-and-location) tolerancing accumulates differently - true position is clearer and can allow larger zones.

## Virtual Size Concept
- **Virtual condition:** the worst-case boundary = MMC size ± geometric tolerance; the gauge must fit within or over it.
- **Floating fastener:** clearance in both parts - the hole position tolerance can be the full clearance.
- **Fixed fastener:** the screw is fixed in one tapped part - the position tolerance is halved and applied to both parts.
- **Projected tolerance zone:** extends beyond the feature to allow for fastener tilt (e.g. a perpendicular screw).
- Formula for fixed fasteners: T = (H - F) / 2 per part.

## Assembly with Gasket and Zero True Position Tolerance
- Gaskets compress and absorb variation; zero true-position tolerance at MMC makes the hole size tolerance all "bonus" - the fastener itself is the gauge.
- Practical assemblies use virtual condition and clearance to assure assembly.

## Functional Gauges and Paper Layout Gauging
- **Functional (attribute) gauge:** a hard gauge built to virtual condition that must accept a conforming part - fast Go/No-Go inspection.
- **Paper layout gauging:** a 2D layout on paper or board of part outlines and gauge boundaries to check stack-up before making tools.

**Exam tip:** Practise the fixed-fastener formula T = (H - F)/2 - it is a standard numerical question.

## Quick self-check
1. How many degrees of freedom does a 3-2-1 datum system constrain? - Six: three translation and three rotation.
2. Formula for position error from coordinates? - 2√(Δx² + Δy²).
3. Fixed versus floating fastener? - Fixed: the screw sits in one tapped part, so tolerance is halved; floating: clearance in both parts, so full clearance is shared.
