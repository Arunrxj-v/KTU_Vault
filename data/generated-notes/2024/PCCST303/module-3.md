# Data Structures and Algorithms (PCCST303) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers nonlinear structures: trees (representations, binary trees, traversals, expression trees, binary search trees and heaps with priority queues) and graphs (representations, DFS/BFS, and the single-source all-destinations shortest-path application).

## Tree representation
- A tree is a set of nodes with a parent relation and exactly one root, with no cycles; a subtree is any node with its descendants.
- **Parent-array representation:** store each node's parent index; simple but child search is O(n).
- **Left-child, right-sibling representation:** each node stores a child pointer and a sibling pointer, giving a binary-shaped structure for a general tree.
- Binary trees additionally use sequential arrays (node at index i has children 2i and 2i+1, wasting space if skewed) or linked nodes with left/right pointers.

## Binary trees
- **Types:** full (each node has 0 or 2 children), complete (all levels full except possibly the last, filled left to right), perfect, skewed (degenerate), balanced.
- **Properties:** at most 2^i nodes at level i; at most 2^(h+1) - 1 nodes of height h; in any non-empty binary tree with n leaves, n2 nodes of degree 2 satisfies n0 = n2 + 1.
- **Operations:** insert/delete a node, height, count, search.
- **Traversals:** preorder (node, left, right), inorder (left, node, right), postorder (left, right, node), and level-order (queue-based). Each visits n nodes in O(n).
- **Expression trees:** leaves are operands, internal nodes operators; inorder gives infix (with parentheses), preorder prefix, postorder postfix.

## Binary search trees and heaps
- **BST property:** for every node, all keys in the left subtree are smaller and all keys in the right subtree larger; inorder traversal yields sorted order.
- **BST operations:** search, insert and delete are O(h) where h is the height - O(log n) when balanced, O(n) when skewed. Deletion has three cases: leaf, one child, two children (replace by inorder successor/predecessor).
- **Binary heap:** a complete binary tree with the heap property (min-heap: parent ≤ children). Insert is O(log n) (sift up); delete-min is O(log n) (replace root by the last element and sift down); build-heap is O(n).
- **Priority queue:** an ADT with insert and delete-min (or max), efficiently implemented by a heap.

## Graphs
- A graph G = (V, E): directed or undirected, simple or multigraph; degree, path, cycle, connected component, complete graph, tree as a connected acyclic graph.
- **Representations:** adjacency matrix (O(V²) space, O(1) edge test), adjacency list (O(V + E) space, efficient for sparse graphs), incidence matrix (vertex-edge).
- **DFS:** follow an edge as deep as possible, backtrack; naturally recursive with a visited array, O(V + E); produces a forest and discovers cycles, topological order in DAGs.
- **BFS:** explore level by level with a queue, O(V + E); finds shortest paths in unweighted graphs.
- **Applications - single source all destinations:** the shortest-path problem from one source to every vertex, solved by Dijkstra's algorithm (non-negative weights) using a min-priority queue: repeatedly settle the nearest unsettled vertex and relax its edges, O(E log V) with a heap, O(V²) with an array.

**Exam tip:** For traversal questions, show the visited array and the order of vertices, not just the final sequence.

## Quick self-check
1. What traversal of a BST outputs keys in sorted order? Inorder.
2. When is a BST search O(n)? When the tree is skewed, i.e. its height is n - 1.
3. Which graph representation is better for a sparse graph? Adjacency list, using O(V + E) space.
