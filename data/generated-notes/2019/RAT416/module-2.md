# DESIGN FOR MANUFACTURING AND ASSEMBLY (RAT416) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Deals with dimensional variation: process capability and tolerance cost, geometric tolerances, tolerance grade versus machining process, cumulative tolerance laws, interchangeable manufacture with selective assembly, and control of axial play.

## Tolerance Analysis: Process Capability and Metrics
- Tolerance is the permissible variation of a dimension.
- **Process capability:** Cp = (USL - LSL) / 6σ measures spread; Cpk = min[(USL - µ), (µ - LSL)] / 3σ also accounts for centring.
- Cp/Cpk of at least 1.33 is commonly desired (1.67 for critical features).
- Tolerances have cost - tighter tolerances need better machines, slower processing and more inspection.

## Cost Aspects of Tolerances
- Cost rises steeply as tolerance shrinks, often following a hyperbolic relationship.
- Specify the loosest tolerance that satisfies function; assign tight tolerances only to features that need them.

## Feature and Geometric Tolerances
- GD&T controls: form (flatness, straightness, circularity), orientation (perpendicularity, parallelism), location (position, concentricity), profile and runout.
- Feature control frame: symbol | tolerance | datums.
- GD&T defines a tolerance zone independent of size, allowing bonus tolerance at MMC (maximum material condition).

## Relationship between Tolerance Grades and Machining Processes
- ISO tolerance grades: IT5-IT6 grinding/lapping; IT7-IT8 fine machining; IT9-IT11 general milling/turning; IT12 and coarser casting or rough work.
- Choose the process whose normal capability matches the grade - do not demand grinding tolerance from a casting.

## Cumulative Effect of Tolerances
- Assembly gap = sum of component variations.
- **Worst case (arithmetic):** T_assembly = Σ T_i - guaranteed but pessimistic.
- **Sure-fit law:** statistical union of tolerances giving a sure fit with a defined confidence.
- **Normal law:** if dimensions are normally distributed, the assembly standard deviation is σ = √(Σ σ_i²) - the root-sum-square (RSS) method; for equal capability T_assembly = √(Σ T_i²).
- **Truncated normal law:** real processes are truncated at ±3σ, giving a narrower effective spread - more realistic than the pure normal model.
- **Exam formula:** worst case = ΣT; statistical (normal) = √(ΣT²).

## Interchangeable Part Manufacture and Selective Assembly
- **Interchangeable manufacture:** every part fits any counterpart - needs tight, capable tolerances; simple assembly, higher part cost.
- **Selective assembly:** parts are measured and sorted into groups; matching groups gives a tight fit with looser, cheaper tolerances - at the cost of logistics and leftover parts.
- Example: piston-cylinder pairs in engines.

## Control of Axial Play
- Play must be controlled by design: setting rings, thrust washers, springs.
- **Secondary machining operations:** remove material after trial assembly (e.g. a shim surface milled to size).
- **Laminated shims:** peel shim layers to reach the exact stack height without machining.

**Exam tip:** Show both worst-case and RSS sums for a stack; the examiner looks for √(ΣT²).

## Quick self-check
1. Define Cpk. - The minimum of (USL-µ)/3σ and (µ-LSL)/3σ; capability adjusted for centring.
2. Which tolerance grades suit general milling? - About IT9-IT11.
3. When is selective assembly preferred? - When component tolerances are expensive and the assembly fit must be tight.
