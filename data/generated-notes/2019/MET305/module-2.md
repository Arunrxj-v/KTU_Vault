# INDUSTRIAL AND SYSTEMS ENGINEERING (MET305) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module covers production planning and control, inventory management, lean supply concepts and maintenance. It connects the aggregate planning level to material requirements, then to the detailed inventory models (EOQ, P and Q systems, selective control), JIT and supply chains, and finally to breakdown, preventive and predictive maintenance.

## Production Planning and Control (PPC)

PPC functions: forecasting, aggregate planning, master production scheduling, material requirements planning (MRP), capacity planning, scheduling, dispatching and follow-up.

- **Aggregate production planning:** matches capacity to demand over the medium term (roughly 6-18 months). Strategies: chase (vary output/workforce), level (constant output, vary inventory), and mixed. It balances inventory, workforce, overtime and subcontracting costs.
- **MRP:** inputs are the master production schedule, bill of materials and inventory records; the logic computes gross requirements, nets them against on-hand stock and scheduled receipts, applies lot sizing, and offsets by lead time to produce planned order releases.

**Exam tip:** MRP answers "what to order and when"; the master production schedule is its driver.

## Inventory Management

- **EOQ model:** Q* = √(2DS/H), where D = annual demand, S = ordering cost per order, H = holding cost per unit per year. Assumptions: constant demand, no shortages, known costs, instantaneous replenishment.
- **Discount models:** compare total annual cost at the price-break quantity with the EOQ; a discount is worthwhile if the purchase saving exceeds the extra holding cost.
- **P system (periodic review):** order at fixed intervals; the order quantity varies with the stock position.
- **Q system (continuous review):** order a fixed quantity when the stock reaches the reorder point.
- **Reorder level** = demand during lead time + safety stock.
- **Selective inventory control:** ABC analysis ranks items by annual consumption value (a few A items may account for most of the value); VED (vital, essential, desirable) focuses on criticality; other schemes include XYZ, FSN, HML and SDE. The aim is to concentrate control effort where it matters.
- **JIT:** pull production, small lots, kanban, supplier partnerships and waste elimination - "produce only what is needed, when it is needed".
- **Supply chain management:** coordination of suppliers, manufacturers, distributors and customers; information sharing reduces the bullwhip effect and lead times.

## Maintenance

- **Breakdown (corrective) maintenance:** repair after failure - simple but causes high downtime.
- **Preventive maintenance:** scheduled by time or usage - reduces unexpected failures but may replace healthy parts.
- **Predictive (condition-based) maintenance:** monitors condition - vibration analysis, oil analysis, thermography, acoustic emission - to predict failure and schedule repair just in time.

**Exam tip:** Preventive is schedule-driven; predictive is condition-driven - a standard two-mark distinction.

## Quick self-check

1. Give the EOQ formula and its symbols. - Q* = √(2DS/H): D annual demand, S ordering cost, H holding cost per unit per year.
2. Differentiate P and Q inventory systems. - P: fixed review period, variable order quantity; Q: continuous review, fixed order quantity.
3. What is ABC analysis? - Classification of inventory items by annual consumption value to prioritise control effort.
