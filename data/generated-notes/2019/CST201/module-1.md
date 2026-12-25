# DATA STRUCTURES (CST201) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module lays the foundation for the course: what data structures are, how abstraction separates interface from implementation, and how algorithms are analysed in time and space. It then applies these ideas to array-based structures - polynomials, sparse matrices, stacks, multi-stacks, queues and circular queues.

## Definitions and Basic Terminology
A data structure is an organised collection of data with operations defined on it. Basic terms include data (raw facts), data item, record, field, and file. Structures are classified as primitive (integer, float, character, pointer) or non-primitive, and non-primitive ones as linear (arrays, stacks, queues, linked lists) or non-linear (trees, graphs). Choosing the right structure balances storage, access speed, and the operations required by the application.

## Data Abstraction
Abstraction hides implementation detail behind a clean interface. An abstract data type (ADT) specifies the values and operations of a type - for example, a stack ADT offers push, pop, peek and isEmpty - without fixing how they are implemented. The same ADT can use an array or a linked list internally. This separation allows programs to be designed, reasoned about, and changed independently of their implementation.

## Performance Analysis: Time and Space Complexity
Algorithm analysis estimates the resources an algorithm needs. Time complexity counts basic operations as a function of input size n; space complexity counts memory, including auxiliary space beyond the input. Analysis is usually worst-case, sometimes average-case. Example: summing an array takes O(n) time and O(1) extra space, while storing n elements takes O(n) space.

## Asymptotic Notations
Asymptotic notation describes growth rates. Big-O, f(n) = O(g(n)), gives an upper bound: f grows no faster than g. Big-Omega (Ω) gives a lower bound, and Big-Theta (Θ) a tight bound. Examples: 3n² + 5n + 2 = Θ(n²), and binary search is O(log n). They ignore constants and lower-order terms, so they compare algorithms for large inputs, not exact run times.

## Polynomial Representation Using Arrays
A polynomial p(x) = a0 + a1x + a2x² + ... + anxⁿ can be stored in an array where index i holds coefficient ai (or a list of (coefficient, exponent) pairs when sparse). Addition compares exponents and adds coefficients; multiplication multiplies pairs and accumulates exponents. Array storage is simple and random-access, but wastes space for sparse polynomials with high degrees.

## Sparse Matrix (Tuple Representation)
A sparse matrix has mostly zero entries. Instead of a full 2-D array, store only non-zero elements as tuples (row, column, value) plus dimensions and the count of non-zeros: e.g. (3, 3, 4) followed by (0, 1, 5), (1, 2, 7)... This saves space when the number of non-zeros is much smaller than rows × columns. Addition and transpose process the tuples directly, though lookup requires searching.

## Stacks and Multi-Stacks
A stack is a last-in-first-out (LIFO) structure with push, pop and peek at one end (top). Array implementation uses a top index and detects overflow/underflow. A multi-stack shares one array among several stacks: an initial split allocates segments, or stacks grow toward each other from both ends. Stacks underlie function calls, expression evaluation, backtracking and parsing.

## Queues and Circular Queues
A queue is first-in-first-out (FIFO): enqueue at the rear, dequeue at the front. In a simple array queue, repeated deletions waste the front space. A circular queue wraps indices modulo the capacity: front = (front+1) % n and rear = (rear+1) % n, with a full/empty distinction (e.g. count or one empty slot). Queues model scheduling, buffering and breadth-first search.

## Quick self-check
1. Give an example of an ADT and one possible implementation. The stack ADT (push/pop/peek) can be implemented with an array or a linked list.
2. What does Θ(n log n) mean? The running time grows exactly on the order of n log n, up to constant factors.
3. Why does a circular queue beat a linear array queue? It reuses freed slots at the front instead of wasting them, avoiding unnecessary shifting or overflow.
