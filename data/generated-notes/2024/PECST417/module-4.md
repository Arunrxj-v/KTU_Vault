# Soft Computing (PECST417) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
Many real problems have several conflicting goals, so no single solution is best. This module introduces multi-objective optimization and the Pareto concepts of dominance and optimality, then surveys collective systems: biological self-organization, Particle Swarm Optimization (PSO), Ant Colony Optimization (ACO), and swarm robotics.

## The multi-objective optimization problem
A multi-objective problem is written
$$\min_{x\in X} \mathbf{f}(x)=\big(f_1(x), f_2(x), \dots, f_k(x)\big), \quad k\ge2.$$
Because objectives usually conflict (cost vs. quality), the goal is not one optimum but a set of trade-off solutions. Principles: normalize objectives, preserve diversity along the trade-off front, and prefer solutions that are both close to the true front and evenly spread.

## Dominance and Pareto optimality
For minimization, solution $a$ **dominates** $b$ if $f_i(a)\le f_i(b)$ for all $i$ and $f_j(a)<f_j(b)$ for at least one $j$. A solution is **Pareto-optimal** (non-dominated) if no feasible solution dominates it; the set of their objective vectors is the **Pareto front**.

Example (minimize both $f_1=x$, $f_2=(x-2)^2$ on $[0,2]$): each $x$ trades one objective against the other, and the non-dominated points form a front rather than a single winner.

**Exam tip:** To test dominance between two points, compare each objective; equal values are allowed, but at least one must be strictly better.

## Optimality conditions
For a Pareto-optimal point in a differentiable unconstrained problem, there exist non-negative weights $\lambda_i$ (not all zero) such that $\sum_i \lambda_i \nabla f_i(x^*)=0$. This is the weighted-sum (scalarization) optimality condition: a Pareto point is optimal for some weighted sum only when the front is convex - non-convex parts of the front can be missed. Other techniques are $\epsilon$-constraint and goal programming.

## Collective systems and biological self-organization
Collective (swarm) intelligence is the emergent, decentralized behavior of many simple agents following local rules. Biological self-organization has four key properties: positive feedback, negative feedback, amplification of fluctuations, and reliance on multiple interactions. Examples: ant trails, bird flocking, fish schools, termite mounds. No leader is needed; macro-level order emerges from micro-level interactions.

## Particle Swarm Optimization (PSO)
Each particle has a position $x_i$ and velocity $v_i$, remembering its personal best $p_i$ and the global best $g$:
$$v_i^{t+1}= w v_i^t + c_1 r_1 (p_i-x_i^t) + c_2 r_2 (g-x_i^t), \qquad x_i^{t+1}=x_i^t+v_i^{t+1},$$
where $w$ is inertia and $c_1,c_2$ are cognitive and social coefficients with random $r_1,r_2\in[0,1]$. Strengths: simple, few parameters, fast. Weakness: premature convergence on multi-modal landscapes.

## Ant Colony Optimization (ACO)
Artificial ants construct solutions by moving through a graph, choosing edges with probability proportional to pheromone $\tau_{ij}^\alpha$ and heuristic desirability $\eta_{ij}^\beta$. After a tour, pheromone is deposited on good paths and evaporates:
$$\tau_{ij}\leftarrow(1-\rho)\tau_{ij}+\sum_k \Delta\tau_{ij}^k.$$
The classic application is the TSP. Evaporation prevents stagnation; the heuristic guides early search. ACO suits combinatorial optimization.

**Exam tip:** Evaporation is the negative feedback; reinforcement is the positive feedback - both are needed for the colony to converge without getting stuck.

## Swarm robotics
Swarm robotics applies these principles to teams of simple physical robots. Desirable properties: scalability (works with many robots), flexibility (adapts to failures), robustness (no single point of failure), and decentralized control. Challenges include local communication, aggregation, task allocation, and hardware cost. Applications: warehouse coordination, environmental monitoring, search and rescue.

## Quick self-check
1. If solution A has $f=(2,5)$ and B has $(2,4)$ for minimization, which dominates?
   - B dominates A (equal on $f_1$, better on $f_2$).
2. What are the two components driving an ant's edge choice in ACO?
   - Pheromone concentration and a heuristic desirability measure.
3. Which PSO term pulls a particle toward the best position found by the whole swarm?
   - The social component $c_2 r_2 (g-x_i)$.
