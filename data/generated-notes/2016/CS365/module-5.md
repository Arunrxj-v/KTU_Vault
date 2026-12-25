# Optimization Techniques (CS365) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers decision making under uncertainty, Monte Carlo simulation, and computational complexity. It connects optimization to real decisions - payoff matrices and decision trees - and explains which problems can be solved efficiently and which cannot.

## Decision making under certainty and uncertainty
**Past KTU question:** "What is decision making under certainty with the help of a suitable example?" When every alternative has a known outcome, you simply compare the outcomes - for example, choosing among three suppliers whose prices and delivery times are known. When outcomes depend on states of nature, the problem is decision making under uncertainty or risk.

**Past KTU question:** "What are the steps involved in decision making procedure?" Define the problem, identify alternatives, identify states of nature, estimate payoffs, choose a criterion, select the best alternative, implement it and review the result.

## Payoff matrix and decision criteria
With alternatives in rows and states of nature in columns, common criteria are:
- **Maximin (pessimistic):** for each alternative take the worst payoff, then choose the best of those.
- **Maximax (optimistic):** choose the alternative with the highest possible payoff.
- **Hurwicz:** weighted average of best and worst, H = α·best + (1−α)·worst, with α the coefficient of optimism.
- **Laplace:** assume states equally likely and maximise the average.
- **Minimax regret:** minimise the maximum opportunity loss.

**Past KTU question:** payoff matrix with Maximin and Hurwicz (α = 0.4) criteria. Worked method with an illustrative matrix (returns in Rs. 1000):

| Alternative | Fair (0.2) | Good (0.5) | Great (0.3) |
|---|---|---|---|
| Bonds | 40 | 50 | 55 |
| Stocks | 10 | 60 | 90 |
| Real estate | −20 | 70 | 120 |

Maximin: Bonds (40) beats Stocks (10) and Real estate (−20). Hurwicz with α = 0.4: Bonds 0.4(55) + 0.6(40) = 46; Stocks 0.4(90) + 0.6(10) = 42; Real estate 0.4(120) + 0.6(−20) = 36 - Bonds again.

**Decision tree:** squares are decision nodes, circles are chance nodes, branches carry probabilities, and expected monetary value (EMV) is computed by rolling back from the leaves. For the matrix above: EMV(Bonds) = 0.2(40) + 0.5(50) + 0.3(55) = 49.5; EMV(Stocks) = 59; EMV(Real estate) = 67 - so real estate is recommended under expected value, although Bonds is safer under Maximin.

**Past KTU question:** decision-tree expected return for investment alternatives with a 20% fair / 50% good / 30% great economy.

## Monte Carlo simulation
Monte Carlo simulation samples random values from the probability distributions of the inputs, evaluates the model for each sample, and builds a distribution of outputs.

Steps: define the model; assign probability distributions to uncertain inputs; generate random numbers; transform them into sampled values (inverse transform); run many trials; analyse the output histogram, mean, percentiles and risk measures.

**Past KTU question (true/false):** "Monte Carlo simulation tells not only what could happen, but also how likely it is to happen." **True** - because it samples inputs from their distributions, it produces likelihoods of outcomes, unlike a single deterministic calculation. More trials reduce the sampling error (which falls as 1/√N).

## Computational complexity
Decision problems are classified by the resources required as the input grows.

- **P:** solvable in polynomial time (sorting, shortest path, linear programming, matching).
- **NP:** a YES answer can be verified in polynomial time with a certificate. Examples: SAT, the travelling salesman decision problem, Hamiltonian cycle, graph colouring, subset sum, knapsack.
- **NP-complete:** in NP, and every NP problem reduces to it in polynomial time. Examples: SAT (Cook-Levin theorem), 3-SAT, clique, vertex cover, TSP decision, subset sum.
- **NP-hard:** at least as hard as every NP problem; need not be in NP itself (e.g. the TSP optimization version, or even undecidable problems such as the halting problem).

**Past KTU question:** "Define NP class problem. Give examples for each." See the lists above for P, NP, NP-complete and NP-hard.

**Past KTU question:** "How does NP-hard differ from NP-complete? Give examples." NP-complete = NP-hard ∩ NP; NP-hard problems need not have a polynomial-time verifiable certificate, so they may be outside NP.

Relations: P ⊆ NP, and the famous open question is whether P = NP. If a polynomial algorithm is found for any NP-complete problem, all of NP would be in P.

**Past KTU question (true/false, justify):** "LP is the set of all decision problems which cannot be solved by a polynomial-time algorithm" - **false**; linear programming is solvable in polynomial time (interior-point methods). "NP-hard is a subset of NP" - **false**; NP-hard problems may lie outside NP. "Tabu search is a traditional algorithm" - **false**; it is a memory-based metaheuristic.

## Quick self-check
1. **State the Maximin criterion.** Answer: choose the alternative whose worst payoff is the largest.
2. **Why is the Monte Carlo statement about likelihood true?** Answer: sampled inputs produce a distribution of outcomes, giving empirical probabilities.
3. **Give one NP-complete problem and one NP-hard problem that is not known to be in NP.** Answer: SAT is NP-complete; the TSP optimization version is NP-hard.
