# Soft Computing (CST444) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers multi-objective optimisation and collective systems. It explains Pareto dominance and optimality, then moves to biologically inspired collective behaviour, including particle swarm optimisation, ant colony optimisation and swarm robotics.

## Multi-objective optimisation problem
A multi-objective problem optimises several conflicting objectives simultaneously: minimise F(x) = (f1(x), …, fk(x)) subject to constraints. Objectives such as cost and performance trade off against each other, so there is usually no single solution that is best in every objective, only a set of compromise solutions.

## Principles of multi-objective optimisation
The goal is to find a well-distributed set of trade-off solutions approximating the Pareto front. Scalarising methods (weighted sum, ε-constraint) convert the problem to single-objective runs, but the weighted sum cannot find points on non-convex parts of the front. Population-based methods (NSGA-II, MOEA/D) approximate the whole front in one run, with diversity preservation and elitism.

## Dominance and Pareto optimality
Solution x dominates y (x ≺ y) if x is no worse in all objectives and strictly better in at least one. A solution is Pareto optimal if no feasible solution dominates it; the Pareto-optimal set is the set of all such solutions, and their objective vectors form the Pareto front. **Exam tip:** dominance is pairwise and does not require global optimality.

## Optimality conditions
Pareto optimality is the standard condition: no improvement in one objective is possible without worsening another. For differentiable problems, suitable Karush–Kuhn–Tucker conditions generalise scalar optimality; convex problems can use weighted-sum optimality, while non-convex problems need other scalarisation or direct MOP methods.

## Collective systems and biological self-organisation
Collective systems consist of many simple agents whose local interactions produce global intelligent behaviour, with no central controller. Biological self-organisation rests on positive feedback (amplification of fluctuations), negative feedback (stabilisation), randomness and multiple interactions, as seen in ant trails, bird flocks, fish schools and termite mounds. Stigmergy, communication through modifications of the environment, is a key mechanism.

## Particle swarm optimisation
PSO models flocking: each particle has a position x and velocity v, updated as v ← wv + c1 r1 (pbest − x) + c2 r2 (gbest − x), then x ← x + v. Here pbest is the particle's best position, gbest the swarm best, w the inertia weight, and c1, c2 cognitive and social coefficients. It is simple and fast but parameter-sensitive.

## Ant colony optimisation
ACO mimics foraging ants depositing pheromone. An artificial ant at node i chooses the next node j with probability proportional to τ_ij^α η_ij^β (pheromone and heuristic desirability). After all ants complete tours (e.g., for the travelling salesman problem), pheromone evaporates by (1 − ρ) and is reinforced on good paths. It handles discrete combinatorial problems well but converges slowly and can stagnate.

## Swarm robotics
Swarm robotics applies collective behaviour to groups of robots: decentralised control, local sensing, scalability, robustness to failure and flexibility. Applications include search and rescue, environmental monitoring and warehouse logistics; challenges include coordination, communication limits, hardware cost and safety.

## Quick self-check
1. When does solution x dominate y? When x is at least as good in every objective and strictly better in at least one.
2. What is the Pareto front? The set of objective vectors of all non-dominated solutions.
3. What does the pheromone in ACO represent? Learned desirability of paths, reinforced by successful ants and reduced by evaporation.
