# Soft Computing (PECST417) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
Evolutionary computing is a family of population-based search methods inspired by natural selection. This module defines its vocabulary, explains the structure of a genetic algorithm (GA), and details the three genetic operators - coding, selection, crossover, and mutation - plus stopping conditions. GAs are especially useful for large, non-linear, multi-modal search spaces where gradient methods are unreliable.

## Evolutionary computing and terminology
A population of candidate solutions evolves over generations under selection pressure. Standard terms:
- **Individual/chromosome** - one candidate solution, usually encoded as a string.
- **Gene/allele** - a position in the chromosome and its value.
- **Genotype/phenotype** - the encoded form versus the decoded solution.
- **Fitness function** - measures how good an individual is; the objective to maximize.
- **Generation** - one iteration of evaluation, selection, and reproduction.
- **Elitism** - carrying the best individuals unchanged to the next generation.

**Exam tip:** Keep genotype and phenotype distinct: the GA manipulates genotypes; fitness is evaluated on phenotypes.

## Concepts of a genetic algorithm
The simple GA loop:
1. Initialize a random population of $N$ chromosomes.
2. Evaluate the fitness of each.
3. Select parents probabilistically in proportion to fitness (or by tournament/rank).
4. Apply crossover to produce offspring.
5. Mutate offspring with a small probability.
6. Replace the old population (with or without elitism).
7. Repeat until a stopping condition holds; return the best individual.

GAs balance **exploitation** (selection of good solutions) with **exploration** (crossover and mutation creating new ones).

## Coding (representation)
- **Binary coding** - chromosomes are bit strings; simple and classic, but can suffer from Hamming cliffs.
- **Real-valued coding** - each gene is a real number; natural for continuous optimization.
- **Permutation coding** - order-based, used for TSP and scheduling.
- **Gray coding** - adjacent numbers differ by one bit, reducing Hamming cliffs.

## Selection
- **Roulette-wheel (fitness-proportionate):** each individual gets a slice proportional to fitness; suffers with scaling and negative fitness.
- **Tournament:** pick $k$ at random, choose the best; robust and simple.
- **Rank selection:** select by rank rather than raw fitness, avoiding dominance by outliers.
- **Elitism:** preserve the best.
 
**Exam tip:** Roulette-wheel can fail conceptually when all fitness values are tiny or negative unless scaled.

## Crossover
- **Single-point:** cut at one position, swap tails.
- **Two-point/multi-point:** swap the segment between points.
- **Uniform:** each gene comes from either parent with probability ~0.5.

Example: parents $1100|10$ and $0011|11$ with a single-point cut after 4 bits give $110011$ and $001110$.

## Mutation
Mutation flips a random gene with small probability $p_m$ (e.g. bit flip $0\to1$). It restores lost diversity and prevents premature convergence. For permutation codings, swap or inversion mutation preserves feasibility.

**Exam tip:** High mutation approximates random search; very low mutation can trap the population in a local optimum. The typical trade-off is a small $p_m$ with crossover doing the main search.

## Stopping conditions
- A fixed maximum number of generations.
- Fitness threshold reached (or no improvement for $k$ generations).
- Diversity collapsed (population converged).
- Computational budget (time or evaluations) exhausted.

## Quick self-check
1. What is the role of the fitness function?
   - It ranks individuals so that better solutions reproduce more often.
2. Which selection scheme is most robust to fitness scaling issues?
   - Tournament selection.
3. Why is mutation necessary?
   - It maintains diversity and introduces new genetic material, avoiding premature convergence.
