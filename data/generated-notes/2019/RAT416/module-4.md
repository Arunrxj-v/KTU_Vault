# DESIGN FOR MANUFACTURING AND ASSEMBLY (RAT416) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Covers the assembly side of DFMA: minimising part count, standardisation and variety reduction, manual-assembly guidelines, DFA analysis and index, automated assembly, and DFMA software.

## Minimise Part Count
- Fewer parts mean lower assembly cost, less inventory and fewer failure modes.
- Boothroyd's criteria for keeping a part: does it move relative to others, must it be a different material, must it be separate for assembly or service?
- If all answers are no, merge the part with its neighbour.

## Standardisation and Minimise Part Variety
- Use standard fasteners and common components across products and product families.
- Fewer part types simplify purchasing, storage, tooling and learning.
- The ideal is many products from few common parts.

## Design Guidelines for Manual Assembly
- Design for one-hand handling, no holding fixtures and easy orientation (chamfers; symmetry where helpful, obvious asymmetry where orientation matters).
- Insert from above; avoid parts that tangle, nest or stick; avoid flexible parts; make fastening easy.
- Use self-locating features and minimise screws (prefer snaps and clips).
- Make parts easy to grasp and align (size, weight, grip surfaces).

## DFA Analysis and Index
- Boothroyd-Dewhurst method: for each part estimate the handling time (size, weight, symmetry, handling difficulty) and the insertion time (orientation, insertion, fastening).
- Assembly time is the sum over all parts; assembly cost = time × labour rate.
- **DFA index:** a measure of design efficiency, roughly
  **DFA Index = (3 × theoretical minimum number of parts) / estimated assembly time (s)**.
- Lower part count and easier handling raise the index, so it can rank design alternatives.

## Design for Automated Assembly
- Requires repeatable part presentation (vibratory feeders), consistent orientation, high part quality and rigid geometry.
- Rules: parts should feed in a consistent orientation, avoid tangling, suit pick-and-place, have self-aligning features and allow vision guidance.
- Automation economics depend on volume - high volume justifies feeders and tooling investment.
- Types: synchronous indexing machines and flexible robotic cells.

## Introduction to DFMA Software
- Tools such as the Boothroyd-Dewhurst DFMA software compute part count, handling/insertion times, cost and index automatically and support what-if comparisons.
- Case studies commonly show 30-60% part reduction and significant cost savings after redesign.

**Exam tip:** Memorise Boothroyd's three questions for part-count reduction - they carry marks.

## Quick self-check
1. State the three criteria for keeping a part. - Relative movement, different material, and necessity for assembly or service.
2. What does a higher DFA index mean? - A more efficient design: fewer, easier-to-assemble parts relative to assembly time.
3. Give two guidelines for automated assembly. - Consistent part orientation and self-aligning features.
