# Computer Organisation and Architecture (CST202) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module introduces the mathematical tools used to describe algorithm efficiency: asymptotic notation, best/worst/average case analysis, and methods for solving recurrences. These tools let you compare algorithms independently of machine speed and implementation details, which is the foundation for every later design technique.

## Asymptotic Notations (Big-O, Omega, Theta)

Asymptotic notation describes how a function grows as its input size n becomes large, ignoring constant factors and lower-order terms.

- **Big-O (O):** an upper bound. f(n) = O(g(n)) if there exist constants c > 0 and n₀ such that 0 ≤ f(n) ≤ c·g(n) for all n ≥ n₀.
- **Omega (Ω):** a lower bound. f(n) = Ω(g(n)) if f(n) ≥ c·g(n) beyond some n₀.
- **Theta (Θ):** a tight bound. f(n) = Θ(g(n)) when f(n) is both O(g(n)) and Ω(g(n)).

Example: for f(n) = 3n² + 2n + 1, the dominant term is n², so f(n) = O(n²), Ω(n²) and Θ(n²). Growth order for common classes: O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ) < O(n!).

**Exam tip:** Always state the constants c and n₀ when proving a bound formally; for numerical questions simply drop lower-order terms and constant factors.

## Best, Worst, and Average Case Analysis

Case analysis measures an algorithm's cost on different inputs of the same size.

- **Best case:** the cheapest input, e.g. already sorted data for insertion sort → Ω(n).
- **Worst case:** the most expensive input, giving the O bound, e.g. reverse-sorted data for insertion sort → O(n²).
- **Average case:** expected cost over a probability distribution of inputs; requires assumptions about the input model.

Worst case is the usual guarantee quoted; average case matters when inputs are random in practice.

**Exam tip:** Linear search on n elements is O(n) worst, Ω(1) best, and Θ(n) average under a uniform distribution.

## Recurrence Relations (Master Theorem)

Divide-and-conquer cost is naturally expressed as T(n) = aT(n/b) + f(n), where a subproblems of size n/b are solved and f(n) is the divide/combine cost. Let c = log_b a.

- **Case 1:** f(n) = O(n^(c−ε)) → T(n) = Θ(n^c).
- **Case 2:** f(n) = Θ(n^c) → T(n) = Θ(n^c log n).
- **Case 3:** f(n) = Ω(n^(c+ε)) and a·f(n/b) ≤ k·f(n) for k < 1 → T(n) = Θ(f(n)).

Example: merge sort has T(n) = 2T(n/2) + Θ(n). Here a = 2, b = 2, c = 1 and f(n) = Θ(n), so Case 2 gives Θ(n log n).

## Recursion Tree Method

A recursion tree draws each recursive call as a node whose value is the non-recursive work at that level. Summing level by level gives the total cost.

- Level i has a^i nodes, each costing f(n/b^i), giving total a^i·f(n/b^i).
- Sum until the subproblem size reaches 1 (about log_b n levels), then add leaf costs.
- Useful when the Master Theorem's cases do not apply, e.g. uneven splits such as T(n) = T(n/3) + T(2n/3) + n.

**Exam tip:** Draw the tree for T(n) = 2T(n/2) + n: each level sums to n and there are log n + 1 levels → Θ(n log n).

## Iterative Algorithm Analysis

For loops and while-loops, count how many times the basic operation executes as a function of n.

- A single loop over n items is O(n); nested loops multiply, e.g. two nested loops are O(n²).
- For dependent loops (e.g. while n > 0: n = n // 2), count iterations: about log₂ n → O(log n).
- Use summation notation (Σ) to justify the total, then simplify with standard sums.

**Exam tip:** Analyze the loop body, not the number of lines; a triple-nested loop with bounds i<j<k runs Θ(n³) times.

## Quick self-check

1. Is 2n + 10 in Θ(n)? Yes: drop constants and lower-order terms.
2. Solve T(n) = 4T(n/2) + n using the Master Theorem. a = 4, b = 2, c = 2; f(n) = O(n^(2−ε)) → Θ(n²).
3. Why is worst-case analysis preferred for guarantees? It bounds the cost for every input of size n.
