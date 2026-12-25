# DATA STRUCTURES (CST201) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers non-linear structures. It presents trees and their representations, binary trees and their properties, binary tree operations and traversals, binary search trees, and graphs with their representations and two fundamental traversals, depth-first and breadth-first search.

## Tree Terminology and Representation
A tree is a hierarchical structure of nodes connected by edges, with one root and no cycles. Terms include parent, child, sibling, leaf, internal node, degree, height, depth, level, subtree, and forest. It can be represented by parent pointers, child pointers (first-child/next-sibling), or index arrays. Trees model hierarchies such as file systems, expressions, and organisational structures.

## Binary Trees: Types and Properties
A binary tree restricts each node to at most two children (left, right). Types include full (every node has 0 or 2 children), complete (all levels filled except possibly the last, filled left to right), perfect (all leaves at the same level), balanced, and skewed. Key properties: maximum nodes at level l is 2^l; maximum nodes in a tree of height h is 2^(h+1) − 1; a binary tree with n nodes has n − 1 edges.

## Binary Tree Representation
Sequential (array) representation stores the node at index i with children at 2i + 1 and 2i + 2; it is compact for complete trees but wastes space for skewed ones. Linked representation uses nodes with left and right pointers plus data. Threaded binary trees reuse NULL pointers as inorder threads to speed up traversal.

## Binary Tree Operations and Traversals
Operations include insertion, deletion, search, height/depth computation, and node counting. Traversals visit every node: preorder (root, left, right), inorder (left, root, right), postorder (left, right, root), and level order using a queue. Inorder traversal of a binary search tree yields sorted output. Recursive implementations are O(n); level order is O(n) with O(width) queue space.

## Binary Search Trees
A BST satisfies: for each node, all keys in the left subtree are smaller and all in the right subtree are larger. Search compares the key and descends left or right, O(h) where h is the height (O(log n) when balanced, O(n) when skewed). Insertion adds a leaf in the search position; deletion handles three cases (leaf, one child, two children - replace by inorder successor or predecessor). With duplicates, a tie policy must be defined.

## Graph Definitions and Representation
A graph G = (V, E) has vertices and edges, directed or undirected, weighted or unweighted, and may contain cycles. Terms: path, cycle, degree, connected, component, DAG. Representations: adjacency matrix, an |V|×|V| array (O(V²) space, O(1) edge lookup); adjacency list, an array of lists (O(V+E) space, fast iteration over neighbours). Lists are preferred for sparse graphs, matrices for dense ones.

## Depth First Search and Breadth First Search
DFS explores as far as possible along one branch before backtracking, using a stack (or recursion), and marks visited vertices; it is O(V+E) with adjacency lists. BFS explores level by level using a queue, also O(V+E), and finds shortest paths in unweighted graphs. DFS is used for cycle detection, topological sorting, and connected components; BFS for shortest paths and level-order exploration.

## Quick self-check
1. What traversal of a BST gives sorted order? Inorder (left, root, right).
2. What is the maximum number of nodes in a binary tree of height h? 2^(h+1) − 1, counting a single-node tree as height 0.
3. Which graph representation suits a sparse graph? The adjacency list, since space is O(V + E) instead of O(V²).
