# Algorithm Analysis And Design (CST306) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the vocabulary for judging algorithms: what an algorithm is, which resources it consumes, and how cost is expressed and compared as the input grows. It then develops the tools for analysing recursive algorithms, especially recurrence relations and the Master theorem.

## Characteristics of Algorithms
An algorithm is a finite sequence of unambiguous instructions that transforms an input into a desired output.

- **Finiteness:** it terminates after a finite number of steps.
- **Definiteness:** every step is precisely specified.
- **Input/Output:** zero or more inputs, one or more outputs.
- **Effectiveness:** each step is basic enough to be carried out exactly.

**Exam tip:** a program that may not terminate is not an algorithm; this list is a common two-mark question.

## Criteria for Analysing Algorithms

Analysis judges an algorithm by the resources it needs as a function of input size n.

- **Time complexity:** number of basic operations executed.
- **Space complexity:** memory for variables, recursion stack and data structures, excluding the input.
- Correctness, readability and simplicity are also criteria, but asymptotic efficiency is the examinable core.

## Best, Worst and Average Case Complexity

- **Best case B(n):** fewest operations over all inputs of size n.
- **Worst case W(n):** most operations; the usual performance guarantee.
- **Average case A(n):** expected cost under an assumed input distribution.

**Exam tip:** linear search is Θ(1) best and Θ(n) worst and average (the average assumes the key is equally likely at any position).

## Asymptotic Notations

For asymptotically non-negative functions f(n) and g(n):

- **Big-Oh:** f(n) = O(g(n)) if there exist c > 0 and n0 such that 0 ≤ f(n) ≤ c·g(n) for all n ≥ n0 (upper bound).
- **Big-Omega:** f(n) = Ω(g(n)) if f(n) ≥ c·g(n) for all n ≥ n0 (lower bound).
- **Big-Theta:** f(n) = Θ(g(n)) iff f(n) = O(g(n)) and f(n) = Ω(g(n)) (tight bound).
- **Little-oh:** f(n) = o(g(n)) if lim(n→∞) f(n)/g(n) = 0; the bound holds for every constant c.
- **Little-omega:** f(n) = ω(g(n)) if lim(n→∞) f(n)/g(n) = ∞.

Properties: reflexivity (f = O(f), f = Θ(f)), transitivity, symmetry (f = Θ(g) iff g = Θ(f)) and transpose symmetry (f = O(g) iff g = Ω(f)).

Tiny example: 3n² + 5n + 2 = Θ(n²), since it is squeezed between constants times n².

## Classifying Functions by Growth Rate

Increasing order: 1 < log n < √n < n < n log n < n² < n³ < 2ⁿ < n!.

**Exam tip:** compare f(n)/g(n) by limits; logarithms grow slower than any positive power, exponentials faster than any polynomial.

## Time and Space Complexity of Simple Algorithms

- Array summation: Θ(n) time, Θ(1) extra space.
- Naive matrix multiplication: Θ(n³).
- Bubble sort: Θ(n²) worst and average, Θ(n) best with a swap flag.
- Binary search on a sorted array: Θ(log n).

## Analysis of Recursive Algorithms

A recursive algorithm is described by a recurrence T(n) = a·T(n/b) + f(n) with a base case.

- **Iteration method:** repeatedly substitute and sum the terms. T(n) = 2T(n/2) + n expands to n + n + ... (log n levels) = Θ(n log n).
- **Recursion tree:** draw each node's cost and sum level by level.
- **Substitution method:** guess a bound, then prove it by induction with constants n0 and c.
- **Master theorem:** for T(n) = aT(n/b) + f(n), a ≥ 1, b > 1:

1. If f(n) = O(n^(log_b a − ε)) then T(n) = Θ(n^(log_b a)).
2. If f(n) = Θ(n^(log_b a)) then T(n) = Θ(n^(log_b a) log n).
3. If f(n) = Ω(n^(log_b a + ε)) and a·f(n/b) ≤ c·f(n) for some c < 1, then T(n) = Θ(f(n)).

**Exam tip:** merge sort T(n) = 2T(n/2) + Θ(n) is case 2 → Θ(n log n); binary search T(n) = T(n/2) + 1 is case 2 → Θ(log n).

## Quick self-check

1. Is 2^(n+1) = O(2ⁿ)? Yes: 2^(n+1) = 2·2ⁿ ≤ c·2ⁿ with c = 2.
2. Solve T(n) = 9T(n/3) + n. Master theorem case 1 → Θ(n²).
3. Why is Θ a stronger statement than O? Θ bounds the function from both above and below; O bounds only from above.
