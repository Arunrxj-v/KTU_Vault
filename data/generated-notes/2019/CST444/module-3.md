# Soft Computing (CST444) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces evolutionary computing and the genetic algorithm. It defines the standard vocabulary, explains how a GA mimics natural selection, and works through the operator set: encoding, selection, crossover, mutation and the conditions used to stop a run.

## Evolutionary computing and its terminologies
Evolutionary computing is a family of population-based, stochastic optimisation methods inspired by natural evolution, including genetic algorithms, evolution strategies, evolutionary programming and genetic programming. Standard terms: gene (a basic unit), chromosome/individual (a candidate solution), genotype (encoded form) and phenotype (decoded value), population, generation, fitness function, selection, crossover, mutation and elitism.

## Concepts of genetic algorithms
A GA maintains a population of encoded candidates, evaluates each with a fitness function, and repeatedly applies selection, crossover and mutation to produce the next generation, favouring fitter individuals. It trades guaranteed optimality for broad, derivative-free search over rugged landscapes, guided by the schema theorem (short, low-order, high-fitness schemata increase in frequency).

## Operators in GA: coding
Encoding decides how a solution is represented: binary strings, Gray code (adjacent values differ by one bit), integer, real-valued, permutation (for routing problems) and tree encodings. Encoding affects the meaning of crossover and mutation, so it is chosen to fit the problem.

## Selection
Selection chooses parents with probability related to fitness. Roulette-wheel selection samples proportional to fitness; tournament selection picks the best of k random individuals; rank selection uses rank instead of raw fitness to avoid dominance by super-fit individuals; elitism copies the best individuals unchanged. Selection pressure balances exploitation and diversity.

## Crossover
Crossover recombines parents: single-point swaps the tails after one cut, two-point swaps a middle segment, and uniform mixes genes at random. For permutations, order crossover preserves ordering constraints. It is applied with probability p_c and exploits existing building blocks.

## Mutation
Mutation flips bits, swaps genes or perturbs values with a small probability p_m. It maintains diversity, prevents premature convergence, and explores neighbourhoods that crossover cannot reach. Too much mutation turns the GA into random search; too little leads to stagnation.

## Stopping conditions for genetic algorithms
A run stops when it reaches a maximum number of generations, a fitness threshold or target error, no improvement for a fixed number of generations, population convergence (low diversity), or a time/evaluation budget.

## Quick self-check
1. What is the difference between genotype and phenotype? Genotype is the encoded representation; phenotype is the decoded solution it represents.
2. Why is mutation necessary if crossover already searches? Mutation introduces new genetic material and maintains diversity, allowing escape from local optima.
3. Name two stopping criteria for a GA. Maximum generations and no improvement over a fixed number of generations.
