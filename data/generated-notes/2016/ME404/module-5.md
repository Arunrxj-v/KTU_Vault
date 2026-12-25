# Industrial Engineering (ME404) - Module 5
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Production planning and control decides what to make, when, how and by whom, then tracks it. Inventory control decides how much material to hold at each stage. Together they balance customer service against cost.

## Importance and types of production
Planning sets objectives, forecasts demand and allocates resources; control compares actual with plan and corrects deviations.
- **Job production:** one-off, customised, high variety, low volume; general-purpose machines; skilled labour.
- **Batch production:** lots repeated; moderate variety; setup between batches.
- **Mass/flow production:** large volume of a standard product; specialised machines; line layout.

## Product design and life cycle
Need for a new product: market demand, competition, technology, cost. **Product life cycle:** development → introduction → growth → maturity → decline. Each stage changes production, pricing and promotion decisions.

## Functions of production control
- **Routing:** determine the sequence of operations and the route through the plant.
- **Scheduling:** fix start and finish times of jobs; master schedule and priority rules.
- **Dispatching:** release jobs and instructions to the shop floor; job cards.
- **Follow-up (expediting):** check progress against schedule and correct delays.

## Gantt charts
A **Gantt load chart** shows machines or departments against time to reveal over- and under-loading. A **Gantt progress chart** compares planned and actual progress of jobs.

## Inventory control
Inventory: raw materials, work-in-progress, finished goods, spare parts. Functions: decouple stages, cover lead time, buffer uncertainty, allow seasonal or bulk buying. Costs: ordering (setup), holding (carrying), shortage.

**Economic order quantity:**

`EOQ = sqrt(2DS / H)`

where D = annual demand, S = ordering cost per order, H = holding cost per unit per year. At the EOQ, ordering cost equals holding cost.

**Reorder level** = demand during lead time + safety stock = `d × L + safety stock`.

Example: D = 10,000 units/year, S = ₹100, H = ₹20/unit-year → EOQ = sqrt(2×10,000×100/20) = 316 units.

**Selective inventory control:** ABC (by annual consumption value - A items tight control, C loose), VED (vital, essential, desirable), FSN (fast, slow, non-moving), SDE (scarce, difficult, easy), HML (high, medium, low value).

**Exam tip:** EOQ ignores quantity discounts and stock-out costs - recalculate with the discount price when those exist.

## Quick self-check
1. Differentiate routing and scheduling. - Routing fixes the sequence of operations; scheduling fixes when they run.
2. State the EOQ formula. - sqrt(2DS/H).
3. What is ABC analysis? - Classification of items by annual consumption value for selective control.
