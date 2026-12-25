# Soft Computing Techniques (221EME043) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers evolutionary and swarm-based optimisation: genetic algorithms, their operators and parameters, and related techniques such as particle swarm optimisation and ant colony optimisation.

## Genetic algorithms (GA)

A genetic algorithm is a population-based stochastic search inspired by natural selection and genetics.

Representation and components:
- **Chromosome** – a candidate solution encoded as a string (binary, real, permutation).
- **Fitness function** – evaluates solution quality.
- **Selection** – chooses parents (roulette wheel, tournament, rank).
- **Crossover** – recombines parents (single-point, two-point, uniform).
- **Mutation** – randomly alters genes to maintain diversity.
- **Replacement** – forms the next generation (elitism, generational).

Basic cycle: initialise population → evaluate fitness → select → crossover → mutate → replace → repeat until termination.

Key points:
- Schemata theory explains building-block propagation.
- Population size, crossover and mutation rates control exploration vs exploitation.
- Elitism preserves the best solutions.

Tiny example: for maximising \(f(x)=x^2\) on 5-bit binary strings, "10110" corresponds to \(x=22\) and fitness \(484\).

**Exam tip:** Write the roulette-wheel selection probability: \(p_i = f_i / \sum_j f_j\). Handle negative fitness by shifting.

## GA parameters and convergence

Key points:
- Too-high mutation destroys good solutions; too-low mutation causes premature convergence.
- Crossover exploits existing structures; mutation explores new ones.
- Termination: maximum generations, fitness threshold, or stagnation.
- Constraint handling: penalty functions, repair, feasibility-preserving operators.

## Particle swarm optimisation (PSO)

PSO models social behaviour of flocks. Each particle has position \(x_i\) and velocity \(v_i\), updated as:
\[
v_i \leftarrow w v_i + c_1 r_1 (p_i - x_i) + c_2 r_2 (g - x_i), \quad x_i \leftarrow x_i + v_i
\]
where \(p_i\) is the particle's best position, \(g\) the global best, \(w\) inertia, \(c_1,c_2\) acceleration coefficients and \(r_1,r_2\) random numbers.

Key points:
- Simple, few parameters, continuous-domain friendly.
- Inertia weight balances exploration and exploitation.
- Can suffer premature convergence on multimodal problems.

## Ant colony optimisation (ACO)

ACO simulates ants depositing pheromone on good paths. For travelling-salesman-style problems, the probability of moving from \(i\) to \(j\):
\[
p_{ij} = \frac{\tau_{ij}^{\alpha}\,\eta_{ij}^{\beta}}{\sum_{k \in \text{allowed}} \tau_{ik}^{\alpha}\,\eta_{ik}^{\beta}}
\]
where \(\tau\) is pheromone, \(\eta\) heuristic desirability, \(\alpha,\beta\) relative influence. Pheromone evaporates and is reinforced by good solutions.

Key points:
- Well suited to combinatorial problems (TSP, routing, scheduling).
- Pheromone evaporation avoids stagnation.
- Parameter tuning and run time are practical issues.

## Applications and comparison

Applications: engineering design, scheduling, machine learning feature selection, robotics, network routing.

Quick comparison:
- GA: general, flexible encoding, good for mixed representations.
- PSO: simple, fast, continuous optimisation.
- ACO: strong for graph/combinatorial problems.

**Exam tip:** A comparison table of GA, PSO and ACO (inspiration, representation, strengths) is a likely question.

## Quick self-check
1. List the main GA operators. — Selection, crossover, mutation (plus replacement/elitism).
2. Write the PSO velocity update. — \(v_i \leftarrow w v_i + c_1 r_1 (p_i - x_i) + c_2 r_2 (g - x_i)\).
3. What is the role of pheromone evaporation in ACO? — It prevents stagnation on early paths and allows forgetting of poor choices.
