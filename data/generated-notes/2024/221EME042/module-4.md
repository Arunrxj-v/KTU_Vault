# Production & Operations Management (221EME042) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers planning and control of production: demand forecasting, aggregate planning, master scheduling, material requirements planning and inventory control. These are the day-to-day decision systems that match supply with demand.

## Demand forecasting

Forecasting estimates future demand from historical data and judgement.

Key methods:
- **Moving average:** average of the last \(n\) periods.
- **Weighted moving average:** weights reflect importance of recent data.
- **Exponential smoothing:**
\[
F_{t+1} = \alpha D_t + (1-\alpha) F_t
\]
where \(\alpha\) is the smoothing constant (\(0<\alpha<1\)).
- **Trend/regression** for long-term patterns.

Accuracy measures: mean absolute deviation (MAD), mean squared error (MSE), tracking signal.

Key points:
- Forecasts are always wrong; they should include an error estimate.
- Short horizons are more accurate than long ones.
- Causal and qualitative methods complement time-series methods.

**Exam tip:** Exponential-smoothing numericals are common; a higher \(\alpha\) reacts faster to recent demand but is less stable.

## Aggregate planning

Aggregate planning sets production rate, workforce and inventory levels over an intermediate horizon (3–18 months) to meet demand at minimum cost.

Key chase vs level strategies:
- **Chase** – adjust capacity (hiring/firing, overtime) to match demand.
- **Level** – keep output steady and absorb demand variation with inventory and backlogs.
- Mixed strategies combine both.

Costs considered: regular time, overtime, hiring, layoff, inventory holding, shortage/backlog.

Tiny example: a level plan builds inventory in low-demand months and draws it down in peak months.

## Master Production Schedule (MPS) and MRP

The MPS specifies what end items will be produced and when. MRP explodes the MPS through the bill of materials to plan components.

MRP inputs: MPS, bill of materials (BOM), inventory records, lead times.
MRP outputs: planned orders and purchase orders by item and date.

Net requirement:
\[
\text{Net requirement} = \text{Gross requirement} + \text{Safety stock} - \text{On-hand inventory} - \text{Scheduled receipts}
\]

Key points:
- MRP works best for dependent-demand items (assemblies and components).
- Explosion offsets requirements by lead time.
- Capacity check follows with capacity requirements planning (CRP).

**Exam tip:** Keep the difference clear: MPS is about end products; MRP is about components.

## Inventory control

Inventory decouples stages, buffers uncertainty and allows economies of scale, but ties up capital.

Key points:
- Costs: ordering/setup, holding, shortage.
- **Economic order quantity (EOQ):**
\[
Q^* = \sqrt{\frac{2DS}{H}}
\]
where \(D\) = annual demand, \(S\) = ordering cost, \(H\) = holding cost per unit per year.
- Reorder point \(= \text{lead-time demand} + \text{safety stock}\).
- ABC analysis classifies items by value to focus control effort.
- Just-in-time (JIT) reduces inventory by pulling production on demand.

Tiny example: \(D=10{,}000\), \(S=₹100\), \(H=₹10\) → \(Q^*=\sqrt{200{,}000}=447\) units.

## Quick self-check
1. Write the exponential smoothing equation. — \(F_{t+1} = \alpha D_t + (1-\alpha)F_t\).
2. Name the three inputs of MRP. — MPS, bill of materials, inventory records (plus lead times).
3. What does a higher \(\alpha\) do in exponential smoothing? — Gives more weight to recent demand, reacting faster but less smoothly.
