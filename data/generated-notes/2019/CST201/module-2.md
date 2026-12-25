# DATA STRUCTURES (CST201) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module studies dynamically allocated linear structures. It covers the singly linked list and its operations, using linked lists to implement stacks and queues, representing polynomials with linked nodes, and the doubly linked list. The emphasis is on pointer manipulation and on how linked allocation supports efficient insertion and deletion.

## Singly Linked List Structure
A singly linked list is a chain of nodes, each containing a data field and a pointer (next) to the following node; the last node's pointer is NULL and a head pointer references the first node. Unlike arrays, nodes are scattered in memory and connected by links, so the list grows and shrinks on demand without shifting elements. Access is sequential from the head.

## Operations on Singly Linked List
Core operations: traversing (follow next pointers), inserting at the front, at the end, or after a given node, deleting a node (adjust the predecessor's next), searching for a key, and counting or reversing the list. Insertion at a known position is O(1) after reaching it; traversal is O(n). Care is needed with edge cases: empty list, single-node list, and deleting the head.

## Stacks and Queues Using Linked Lists
A linked stack pushes and pops at the head, O(1) with no overflow limit except memory. A linked queue keeps both front and rear pointers: enqueue at the rear, dequeue at the front, both O(1). These implementations avoid the fixed capacity of arrays and are ideal when the maximum size is unknown.

## Polynomial Representation Using Linked Lists
Each term becomes a node (coefficient, exponent, next), kept in decreasing exponent order. Addition merges two sorted lists term by term; multiplication repeatedly combines terms and inserts without duplicate exponents. Compared with arrays, linked lists store only non-zero terms, handle arbitrary degrees, and make insertion natural - at the cost of extra pointer memory and no random access.

## Doubly Linked List
A doubly linked list node has prev and next pointers in addition to data. It supports traversal in both directions and O(1) deletion of a node given a pointer to it, since the predecessor is directly reachable. Insertions at the front, end, or before a node are similarly easy; the cost is two pointers per node and more careful updates. It is the basis for deques and for LRU cache implementations.

## Quick self-check
1. What is the time to insert at the head of a singly linked list? O(1) - just create a node and point it to the old head.
2. Why does a linked queue need a rear pointer? Enqueue at the rear would otherwise require an O(n) traversal.
3. What advantage does a doubly linked list have over a singly linked list? Bidirectional traversal and O(1) deletion when the node pointer is known.
