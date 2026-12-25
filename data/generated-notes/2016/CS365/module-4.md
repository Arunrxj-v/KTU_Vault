# Optimization Techniques (CS365) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers metaheuristics - genetic algorithms, simulated annealing and tabu search - that find good solutions to hard combinatorial problems where exact methods are too slow. It compares their mechanisms, terminology and parameter choices.

## Genetic Algorithms (GA)
GA mimics natural selection on a population of encoded solutions.

- **Chromosome:** an encoded candidate solution (e.g. a bit string or a permutation).
- **Gene:** one position or component of the chromosome; **allele** is the value at that gene.
- **Fitness:** the objective value (or a scaled version) that ranks individuals.

**Past KTU question:** "What are chromosomes, genes and allele in Genetic Algorithm?"

**Simple GA procedure (flow chart):**
1. Initialise a random population.
2. Evaluate fitness of each individual.
3. Select parents (roulette wheel, tournament, rank).
4. Apply crossover to form children.
5. Mutate children with probability p_m.
6. Replace the old population (generational or elitist).
7. Stop when a maximum number of generations or a target fitness is reached.

**Past KTU question:** "Describe the simple Genetic Algorithm with the help of a flow chart."

**Crossover types:**
- Single-point: cut at one position and swap tails.
- Two-point: swap the segment between two cuts.
- Uniform: each gene is inherited independently with probability ½.
- Order crossover (OX): for permutations, copies a segment and fills the rest in order.

**Past KTU question:** "Explain any 3 types of crossover process in Genetic algorithm, with examples." Example for single-point: parents 110|010 and 001|111 → children 110111 and 001010.

**Mutation:** bit-flip for binary strings; swap or inversion for permutations. It maintains diversity and prevents premature convergence.

**TSP with GA:** permutation chromosome, order crossover, swap mutation, fitness = 1/tour length. **Past KTU question:** "Explain recombination, mutation and evaluation in solving the travelling salesman problem using genetic algorithm."

**Job scheduling with GA:** chromosome = sequence of jobs (or priority list), fitness = makespan or total tardiness, order-based crossover, swap mutation. **Past KTU question:** "Write the procedure to solve the job scheduling problem using Genetic algorithm."

**GA versus Evolutionary Strategies (ES):**
- Representation: GA classically binary, ES mainly real-valued.
- Operators: GA uses crossover as the main operator; ES emphasises mutation with self-adaptive step sizes.
- Selection: GA often uses generational replacement; ES uses (μ + λ) or (μ, λ) strategies.
- Similarities: both are population-based, stochastic, fitness-driven and share the generate-and-test loop.

**Past KTU question:** "Outline the similarities and differences between Genetic Algorithms and Evolutionary Strategies."

## Simulated Annealing (SA)
SA mimics the slow cooling of a metal to reach a low-energy state.

- Start from an initial solution and an initial temperature T₀.
- Generate a neighbouring solution and evaluate ΔE = E(new) − E(current).
- Accept if ΔE ≤ 0; otherwise accept with the **Metropolis probability** p = exp(−ΔE/T).

**Metropolis criterion role:** it allows occasional uphill moves, letting the search escape local optima early (high T) while becoming increasingly greedy as T falls. **Past KTU question:** "What is the role of the Metropolis acceptance criterion in simulated annealing?"

**Algorithm:** repeat an inner loop at each temperature until equilibrium, then cool, T_{k+1} = α T_k (α typically 0.9-0.99), and stop when T is very small or no improvement occurs. **Past KTU question:** "Explain the solution process of simulated annealing with a diagram."

**Annealing schedule issues:**
- initial temperature (high enough to accept most moves);
- cooling rate (too fast → local optimum, too slow → long runtime);
- length of the Markov chain at each temperature;
- stopping rule;
- balance between solution quality and computation time.

**Past KTU question:** "What are the different issues related to annealing schedules? Explain."

**Job-shop scheduling with SA:** an initial schedule can be built by a dispatching rule (e.g. shortest processing time) or randomly; neighbours come from swapping adjacent operations on the critical machine; the objective is the makespan. **Past KTU question:** "Explain the initialisation procedure in the simulated annealing approach to Job Shop Scheduling problem."

## Tabu Search
Tabu search is a local search with memory: it explores the best admissible move in a neighbourhood and forbids reversing recent moves for a number of iterations to avoid cycling.

**Components:**
- current solution and neighbourhood structure;
- tabu list (recent moves or attributes) and tabu tenure;
- aspiration criterion (override tabu if a move gives a new global best);
- move evaluation and best-move selection;
- intensification and diversification strategies;
- stopping criterion.

**Past KTU question:** "What are the important components of Tabu search? Draw a diagram connecting all these components and show the solution process." Diagram: initial solution → neighbourhood generation → evaluate moves → tabu check + aspiration → choose best admissible → apply move → update tabu list → repeat until stopping rule.

**Past KTU question (true/false):** "Tabu search is a traditional algorithm" - **false**. It is a modern metaheuristic with adaptive memory, not a classical exact method like simplex or branch and bound.

## Quick self-check
1. **What is a chromosome in GA?** Answer: the encoded representation of a candidate solution.
2. **Write the Metropolis acceptance probability.** Answer: p = exp(−ΔE/T) for worse solutions (accept always if ΔE ≤ 0).
3. **What is the purpose of a tabu list?** Answer: to forbid recently visited moves and so avoid cycling and premature convergence.
