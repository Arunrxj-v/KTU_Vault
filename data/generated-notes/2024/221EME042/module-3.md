# Production & Operations Management (221EME042) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the strategic decisions of where to locate a facility and how to lay it out, plus the basics of capacity planning. These decisions are long-term and expensive to reverse, so they are analysed carefully before investment.

## Facility location

Location decisions place a facility where operating and distribution costs are minimised and service is adequate.

Key factors:
- Proximity to markets, raw materials and suppliers.
- Labour availability, skills and cost.
- Infrastructure: transport, power, water, utilities.
- Government incentives, taxes, environmental rules.
- Quality of life and climate.

**Exam tip:** Distinguish *manufacturing location factors* (materials, labour, utilities) from *service location factors* (customer proximity, traffic, demographics).

## Location evaluation methods

Common quantitative methods are the factor-rating method, locational break-even analysis and the centre-of-gravity method.

**Factor rating:** score each site on weighted factors:
\[
\text{Score}_j = \sum_i w_i \, s_{ij}
\]
where \(w_i\) is the weight of factor \(i\) and \(s_{ij}\) the score of site \(j\).

**Break-even location:** compare total cost \(TC = FC + vQ\) for each site; choose the site with lowest cost at the expected volume \(Q\).

Tiny example: Site A has fixed cost ₹10,00,000 and variable cost ₹50/unit; Site B has fixed cost ₹6,00,000 and variable cost ₹70/unit. At \(Q = 25{,}000\): A = ₹22.5 lakh, B = ₹23.5 lakh, so A is cheaper.

**Centre of gravity:**
\[
X^* = \frac{\sum x_i W_i}{\sum W_i}, \quad Y^* = \frac{\sum y_i W_i}{\sum W_i}
\]

Key points:
- Factor rating handles both qualitative and quantitative criteria.
- Break-even analysis assumes known, linear costs.
- Centre of gravity minimises weighted transport distance.

## Layout design and analysis

Layout decisions determine material flow, space use and worker safety.

Key points:
- Process layout is analysed with travel charts, relationship charts and load–distance analysis.
- Product layout is balanced using cycle time and line balancing:
\[
\text{Cycle time} = \frac{\text{Production time per period}}{\text{Required output per period}}
\]
\[
\text{Theoretical minimum stations} = \left\lceil \frac{\sum \text{task times}}{\text{Cycle time}} \right\rceil
\]
- Line balance efficiency \(= \frac{\sum \text{task times}}{\text{stations} \times \text{cycle time}} \times 100\%\).

Tiny example: 8 minutes of total task time, cycle time 2 minutes → at least 4 stations.

**Exam tip:** Line balancing numericals are common; always check precedence constraints, not just station count.

## Capacity planning

Capacity is the maximum output an operation can achieve in a given time. Capacity planning balances demand with resources.

Key points:
- Design capacity is theoretical maximum; effective capacity accounts for planned losses; actual output reflects unplanned losses.
- Utilisation \(= \text{actual output} / \text{design capacity}\).
- Efficiency \(= \text{actual output} / \text{effective capacity}\).
- Strategies include leading, lagging and matching capacity to demand.

Tiny example: design capacity 1,000 units/day, effective 850, actual 800 → utilisation 80%, efficiency 94%.

## Quick self-check
1. When is break-even location analysis valid? — When costs are known and roughly linear over the expected volume range.
2. What does the centre-of-gravity method find? — The location minimising weighted transport distance.
3. Define utilisation. — Actual output divided by design capacity, usually expressed as a percentage.
