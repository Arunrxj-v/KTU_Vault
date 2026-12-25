# Algorithms And Data Structures (RAT401) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 3 covers trees: terminology, binary trees and their representations, the three depth-first traversals, expression trees, and binary search trees.

## Tree terminology

A tree is a connected acyclic graph with one root. Terms: parent, child, sibling, leaf, internal node, degree, level, height, depth, subtree, ancestor. A binary tree has at most two children per node; a full binary tree has 0 or 2 children; a complete binary tree is filled level by level from the left.

## Binary tree representation

**Past KTU question:** Draw the binary tree whose sequential representation is given.

Sequential (array) representation stores a node at index i with children at 2i and 2i+1 (1-based). From an array, draw the root, then attach each non-empty entry as a child of its parent index; gaps mean a missing child. The linked representation uses nodes with left and right pointers instead, which is more flexible for arbitrary shapes.

## Tree traversals

**Past KTU question:** Discuss the inorder, preorder and postorder tree traversal recursive algorithms/pseudocodes with suitable examples.

```
INORDER(node):
  if node == null: return
  INORDER(node.left); visit(node); INORDER(node.right)

PREORDER(node):
  if node == null: return
  visit(node); PREORDER(node.left); PREORDER(node.right)

POSTORDER(node):
  if node == null: return
  POSTORDER(node.left); POSTORDER(node.right); visit(node)
```

For a tree with root A, left B (children D, E) and right C (child F): inorder = D B E A F C; preorder = A B D E C F; postorder = D E B F C A. Inorder on a BST gives sorted order. Each traversal is O(n) time and O(h) space for the recursion stack.

## Expression trees

**Past KTU question:** Define expression tree. Construct an expression tree for (a+b*c) + ((d*e+f)*g).

An expression tree has operands as leaves and operators as internal nodes; an inorder traversal gives the infix expression, a postorder traversal gives postfix. Construction: find the lowest-precedence operator outside parentheses and make it the root, then recurse on the left and right subexpressions.

For (a+b*c) + ((d*e+f)*g): root is the central +, left subtree is (a + b*c), right is ((d*e+f)*g). Inside the right, root is *, left is (d*e+f), right is g; inside that, root is +, left is d*e, right is f. The leaves are a, b, c, d, e, f, g.

## Binary search trees

**Past KTU question:** What are binary search trees? Explain their properties.

A BST is a binary tree where, for every node, all keys in the left subtree are smaller and all keys in the right subtree are larger (duplicates handled by a rule).

Properties: inorder traversal is sorted; search, insert and delete are O(h) where h is the height (O(log n) average for balanced trees, O(n) worst case); the minimum is the leftmost node and the maximum the rightmost. Deletion has three cases: leaf, one child, two children (replace with inorder successor or predecessor).

Balanced variants (AVL, red-black) keep h = O(log n).

**Exam tip:** When drawing a tree from a traversal pair, remember that preorder (or postorder) identifies the root and inorder splits it into left and right subtrees; recurse.

## Quick self-check

1. Which traversal of a BST gives sorted output? Answer: inorder.
2. Postfix of an expression tree? Answer: postorder traversal.
3. Worst-case height of a BST built from sorted input? Answer: n−1 (degenerate to a chain).
