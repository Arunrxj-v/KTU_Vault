# Operations Research (ME372) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
Queuing theory models waiting lines, and inventory control balances ordering, holding and shortage costs. This module covers queuing terminology, single- and multi-server models, inventory variables and deterministic inventory models with and without shortages.

## Queuing theory: terminology and classification
- Arrival rate λ, service rate μ, number of servers c, queue discipline, capacity and population.
- Kendall notation A/B/C/K/N/D: M means exponential/Markov, D deterministic, G general.
- Utilisation ρ = λ/(cμ); a stable system needs ρ < 1.
- Measures: Lq (queue length), Ls (system length), Wq (waiting time), Ws (time in system); Little's law L = λW.

## Single-server and multi-server problems
- M/M/1: Lq = λ²/(μ(μ − λ)), Ls = λ/(μ − λ), Wq = Lq/λ, Ws = 1/(μ − λ), Pn = (1 − ρ)ρⁿ.
- M/M/c: use the Erlang-C probability of waiting; Lq = P(wait)·ρ/(1 − ρ), Wq = Lq/λ.
- Applications: ticket counters, machines, call centres and computer systems.
**Exam tip:** Always check ρ < 1 before using the steady-state formulas.

## Inventory control: variables
- Demand rate D, ordering cost S, holding cost H per unit per year, shortage cost B, lead time, order quantity Q, reorder level.
- Total annual cost = ordering cost + holding cost + shortage cost + purchase cost.
- Objectives: minimise total cost, avoid stockouts, control the service level.
- Reorder level = demand during lead time (+ safety stock when demand is uncertain).

## Deterministic inventory models
- Purchasing model without shortages: EOQ Q* = sqrt(2DS/H); number of orders N = D/Q; total cost = (D/Q)S + (Q/2)H.
- Example: if D = 1000 units/year, S = 100 and H = 5, then Q* = sqrt(2×1000×100/5) = 200 units and N = 5 orders per year.
- Manufacturing model without shortages: production rate p exceeds demand d; EPQ = sqrt(2DS/(H(1 − d/p))).
- Purchasing model with shortages: Q* = sqrt(2DS/H · (H + B)/B), with maximum shortage = Q·H/(H + B).
- Manufacturing model with shortages: combine the finite production rate with the shortage cost.
**Exam tip:** Write the total-cost equation, differentiate with respect to Q and set to zero; this earns method marks even if the arithmetic slips.

## Quick self-check
1. Give the M/M/1 formula for average queue length. → Lq = λ²/(μ(μ − λ)).
2. State the EOQ formula. → Q* = sqrt(2DS/H).
3. What is utilisation in a single-server queue? → ρ = λ/μ.
