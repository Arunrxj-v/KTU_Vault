# Data Structures and Algorithms (PCCST303) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the vocabulary of data structures: abstract data types, performance analysis with asymptotic notation, and array-based representations for polynomials and sparse matrices. It then develops the two fundamental linear structures, stacks and queues (including circular and double-ended variants), and their classic use in expression conversion and evaluation.

## Basic concepts and data abstraction
- A **data structure** is an organized collection of data together with the operations defined on it; the choice of structure is driven by the operations a problem needs.
- **Data abstraction** separates the specification (what an ADT does) from the implementation (how it does it). An ADT is defined by its values and operations, e.g. Stack has push, pop, isEmpty, top.
- A **primitive** structure lives in the language (integers, arrays); an **abstract** structure is defined by behaviour and can be implemented many ways (array or linked list).

## Performance analysis
- **Time complexity** counts basic operations as a function of input size n; **space complexity** counts memory beyond the input.
- **Asymptotic notation:** O(f) is an upper bound (∃c, n0: T(n) ≤ c·f(n) for n ≥ n0), Ω(f) a lower bound, Θ(f) both; o(f) is a strict upper bound.
- Typical growth: O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2^n). Constants and lower-order terms are dropped asymptotically.
- Best, average and worst cases are analysed separately; worst case is the usual guarantee.

**Exam tip:** Write the formal definition with the constants c and n0 when asked to "define O-notation"; informal "order of growth" answers lose marks.

## Polynomial and sparse matrix representation using arrays
- A polynomial p(x) = a_nx^n + ... + a_1x + a_0 is stored as a coefficient array, with index equal to exponent; the degree and number of terms must be tracked.
- Sparse polynomials with few non-zero terms can be stored as (coefficient, exponent) pairs, saving space.
- A **sparse matrix** has mostly zeros; the **tuple form (3-tuple)** stores each nonzero entry as (row, column, value), plus dimensions (rows, cols, nonzeros): e.g. `5 6 3` followed by `0 3 8`, `2 1 -4`, `4 5 2`.
- Space is O(t) for t nonzeros, and operations such as transpose and addition are done by scanning the tuples.

## Stacks and queues
- **Stack:** LIFO structure with push, pop, peek, isEmpty; array plus top index, O(1) operations.
- **Multi-stacks:** several stacks share one array; a common layout puts stack 1 at the left, stack k at the right, or divides the array into segments with per-stack top/bottom pointers.
- **Queue:** FIFO with enqueue at rear, dequeue at front; array with front/rear indices.
- **Circular queue:** the array wraps around using rear = (rear + 1) mod size, solving the wasted-space problem of a linear array queue; full when (rear + 1) mod size == front.
- **Double-ended queue (DEQ / deque):** insert and delete at both ends (input-restricted or output-restricted variants), implementable with arrays or linked lists.

## Expression evaluation
- **Infix to postfix (Shunting-yard):** scan left to right; operands go straight to output; operators pop while the stack top has higher or equal precedence (respecting left associativity); '(' is pushed and ')' pops until '('.
- Example: `a + b * c - d` becomes `a b c * + d -`.
- **Evaluating postfix:** push operands; on an operator pop two operands, apply and push the result; the final stack value is the answer.
- Precedence and associativity decide the conversion; postfix needs no parentheses.

## Quick self-check
1. What is the worst-case time to search an unsorted array? O(n).
2. Why use a circular queue? It reuses slots freed by dequeues, avoiding the false-full condition of a linear array queue.
3. Convert `a + b * c` to postfix. `a b c * +`.
