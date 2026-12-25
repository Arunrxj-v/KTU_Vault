# Data Structures and Algorithms (PCCST303) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module replaces contiguous arrays with links: singly linked lists and their operations, stacks and queues built from them, polynomial arithmetic, and doubly and circular variants. It closes with dynamic memory allocation strategies (first-fit, best-fit, worst-fit) and the role of garbage collection and compaction.

## Singly linked lists
- A **node** holds data and a pointer to the next node; the list is accessed through a head pointer, and the last node's link is null (or a sentinel).
- **Operations:** create, insert at front/after a node/end, delete, search, traverse, and length computation; each is O(1) at a known position and O(n) when the position must be found.
- **Advantages:** dynamic size, O(1) insertion/deletion once located, no shifting; **disadvantages:** no random access, extra pointer space, poorer cache locality.
- A stack on a linked list uses insertion/deletion at the head (O(1) push/pop); a queue uses insert at the tail and delete at the head with head and tail pointers.

## Polynomial representation with linked lists
- Each term is a node (coefficient, exponent, link), kept sorted by exponent.
- Addition walks both lists and merges terms with equal exponents, summing coefficients; O(m + n) for lists of m and n terms, and no wasted space for sparse polynomials.
- Multiplication is a nested loop producing products (add exponents, multiply coefficients) followed by merging; O(mn) before simplification.

## Doubly linked lists
- Each node has data, prev and next pointers; with a header/sentinel the list is circular doubly linked.
- Supports O(1) deletion of a given node (without searching for its predecessor) and backward traversal.
- Insertion and deletion must update four links; the cost is extra memory per node.

## Circular linked lists
- The last node points back to the first, so no null link is needed; a single tail pointer gives O(1) access to both ends (tail->next is the head).
- Useful for round-robin scheduling, circular buffers, and merging two lists in O(1).

## Memory allocation: first-fit, best-fit, worst-fit
- The free memory is a list of holes; a request of size n is served by choosing a hole:
  - **First-fit:** first hole large enough, O(n) scan, fast, may fragment the front of the list.
  - **Best-fit:** smallest hole large enough, leaves the smallest leftover, often good but slow (full scan) and creates tiny unusable fragments.
  - **Worst-fit:** largest hole, leaves a big remainder, quick if holes are sorted by size.
- Allocation splits the hole; freeing coalesces adjacent holes. Fragmentation (external and internal) limits performance.

## Garbage collection and compaction
- **Garbage collection** reclaims nodes that are unreachable: reference counting (immediate but cannot handle cycles), mark-and-sweep (mark reachable from roots, then free unmarked), and copying collection (copy live data to a new area).
- **Compaction** slides live blocks together to remove external fragmentation, either as part of collection or separately.
- Garbage collection trades runtime overhead for safety and automatic memory management.

**Exam tip:** For allocation questions, draw the free-list before and after the request and show which hole was chosen - the marks are usually in the diagram.

## Quick self-check
1. Which allocation strategy picks the smallest sufficient hole? Best-fit.
2. Why can a doubly linked list delete a node in O(1)? It can reach the predecessor through the prev pointer.
3. What does mark-and-sweep do? Marks all reachable nodes from roots, then frees the unmarked ones.
