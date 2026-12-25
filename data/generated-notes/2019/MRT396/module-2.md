# Advanced Computer Concept For Automation (MRT396) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the data structures and algorithms that automation software relies on: arrays, lists, stacks, queues, trees, hashing, sorting, searching and complexity analysis. The emphasis is on choosing structures that meet the timing requirements of control and data-logging tasks.

## Complexity analysis
Algorithm efficiency is described with asymptotic notation:
- **O(1)** constant, **O(log n)** logarithmic, **O(n)** linear, **O(n log n)**, **O(n^2)** quadratic, **O(2^n)** exponential.

Key points:
- Big-O bounds the growth rate for large inputs, ignoring constants.
- Worst-case, average-case and best-case costs differ; real-time systems often care about worst case.
- Space complexity matters on embedded controllers with limited memory.

**Exam tip:** a binary search is O(log n) but requires sorted data; a linear scan is O(n) but works on unsorted data.

## Linear structures
- **Array:** contiguous storage, O(1) indexing, costly insertion in the middle.
- **Linked list:** nodes with pointers; O(1) insertion given the node, O(n) search.
- **Stack (LIFO):** push/pop; used for function calls, expression evaluation and undo.
- **Queue (FIFO):** enqueue/dequeue; used for buffering sensor data and task scheduling.
- **Circular buffer:** fixed-size queue ideal for streaming measurements on embedded systems.

Key points:
- Stacks evaluate postfix expressions and support depth-first search.
- Queues support breadth-first search and producer-consumer decoupling.

## Trees and graphs
- **Binary search tree:** ordered tree with average O(log n) search, worst O(n) when unbalanced.
- **Balanced trees (AVL, red-black):** guarantee O(log n).
- **Heap:** complete binary tree with the heap property; priority queues in O(log n).
- **Graph:** vertices and edges; represented by adjacency matrix or adjacency list.

Graph traversals:
- **BFS:** uses a queue; finds shortest paths in unweighted graphs.
- **DFS:** uses a stack or recursion; detects cycles and topological order.

Key points:
- Heaps underlie schedulers that must always run the highest-priority task.
- Dijkstra's shortest path uses a priority queue, O((V+E) log V) with a heap.

## Hashing
A hash table maps keys to buckets through a hash function.
- **Collision handling:** chaining or open addressing (linear probing, quadratic probing, double hashing).
- Average lookup is O(1); worst case O(n).

Key points:
- Load factor controls performance; rehashing restores it.
- Good hash functions distribute keys uniformly.

## Sorting and searching
- **Comparison sorts:** bubble/insertion/selection O(n^2); merge sort and heap sort O(n log n) worst case; quicksort O(n log n) average, O(n^2) worst.
- **Non-comparison sorts:** counting and radix sort run in O(n) for bounded keys.
- **Searching:** linear O(n), binary O(log n) on sorted data.

Key points:
- Merge sort is stable and predictable; quicksort is fast in practice.
- Automation logs often need stable sorting to preserve event order.

**Exam tip:** know at least one O(n log n) sort well enough to trace it on a small array.

## Applications in automation
- Ring buffers for sensor streams.
- Priority queues for real-time task scheduling.
- Trees for product recipes, device hierarchies and bill-of-materials.
- Graphs for plant topology, material flow and network routing.

## Quick self-check
1. Which structure gives O(1) average lookup by key? Answer: a hash table.
2. What traversal uses a queue? Answer: breadth-first search.
3. Why is a circular buffer useful in embedded control? Answer: it reuses fixed memory for streaming data.
