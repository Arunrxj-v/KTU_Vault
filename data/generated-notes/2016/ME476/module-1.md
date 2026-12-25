# Material Handling & Facilities Planning (ME476) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Facilities planning decides the space, layout and equipment needed to produce goods economically. This module covers the design of factory, office and storage layouts, the main layout types, systematic layout planning, and assembly-line design with line balancing.

## Facilities planning and layout design
Facilities planning is the orderly arrangement of buildings, equipment, work stations, storage and services to support the product and process. It covers the factory, offices, storage areas and amenities for the working people.
- Layout decisions are long-term and expensive to change - mistakes are felt for years.
- Information needed: product (P), quantity (Q), routing (R), services (S) and timing (T).
- Storage areas need racks, floor capacity, aisles and access for handling equipment.
- Amenities (rest rooms, canteen, medical, parking) are part of the facility design for the people who work there.

## Types of layout
- **Product layout:** resources arranged by the sequence of operations for a product - high volume, low variety, efficient flow, poor flexibility, high cost of a breakdown.
- **Process layout:** similar functions grouped (lathe section, welding section) - high variety, low volume, flexible, long material travel, more WIP.
- **Combination layout:** product layout inside process departments, common in large plants.
- **Fixed-position layout:** the product stays and the workers and equipment move to it.
- **Cellular layout:** families of parts made in dedicated cells.

## Systematic layout planning (SLP)
Muther's method: gather P-Q-R-S-T data; analyse flow and activity relationships; chart relationships (A absolutely necessary, E especially important, I important, O ordinary, U unimportant, X undesirable closeness); determine space; draw the space-relationship diagram; generate and evaluate alternative layouts (flow-distance, cost comparison); select and install.

## Assembly line design and line balancing
An assembly line is a series of workstations each performing a task, with the product moving at a controlled rate.
- **Cycle time:** `C = available time per period / required output`.
- **Theoretical minimum workstations:** `Nmin = Σ task times / C`.
- **Balance delay (balancing loss):** `(N C − Σ t) / (N C) × 100%`.
Constraints: precedence relationships, and each task time must not exceed the cycle time.
Heuristics: largest-candidate rule, Kilbridge & Wester, ranked positional weight.
Example: Σ t = 40 min and C = 10 min → Nmin = 4 stations.

**Exam tip:** first compute cycle time from demand, then assign tasks respecting precedence; never exceed cycle time at a station.

## Quick self-check
1. Product vs process layout? - Product layout follows the operation sequence for high volume; process layout groups similar functions for high variety.
2. Give the cycle time formula. - C = available time / required output.
3. What is balance delay? - The idle time fraction, (NC − Σt)/(NC).
