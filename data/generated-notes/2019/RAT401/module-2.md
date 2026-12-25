# Algorithms And Data Structures (RAT401) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 2 covers the linear structures: arrays, linked lists, stacks and queues. For each, the representation, the core operations and their complexity, and one or two classic applications are given.

## Arrays

An array stores elements in contiguous memory, accessed by index in O(1). Insertion or deletion in the middle costs O(n) because elements shift. Multidimensional arrays are stored row-major or column-major.

**Past KTU question:** Illustrate with an example the representation of a sparse matrix.

A sparse matrix has mostly zeros, so storing all elements wastes space. Common representations:

- Triplet form: an array of (row, column, value) for each non-zero entry, plus the dimensions and the count.
- Linked representation: each non-zero node stores row, column, value and a link to the next node.
- For a 4×4 matrix with non-zero entries (0,1,5), (2,0,3), (3,3,7), the triplet list has 3 records instead of 16 values.

**Past KTU question:** Write an algorithm/pseudocode to insert an element at a specific index in an array of n elements.

```
INSERT(A, n, pos, x):
  if pos < 0 or pos > n: error
  for i = n down to pos+1:
      A[i] = A[i-1]
  A[pos] = x
  n = n + 1
```

The loop shifts elements right; the cost is O(n) in the worst case.

## Linked lists

A linked list stores each element in a node with a data field and a pointer. Types: singly linked, doubly linked, circular, and circular doubly linked.

**Past KTU question:** Explain the different types of linked list and the advantages of a linked list over an array.

- Singly: one next pointer; traversal one way.
- Doubly: next and prev; easier deletion and reverse traversal, extra memory.
- Circular: last node points to the first; useful for round-robin.
- Advantages over arrays: dynamic size, O(1) insertion/deletion at a known node, no shifting, no contiguous memory needed. Disadvantages: no O(1) random access, extra pointer memory, poorer cache locality.

**Past KTU question:** Design algorithms for a singly linked list: insert y at the beginning; delete the last node.

```
INSERT_BEGIN(head, y):
  node = new Node(y)
  node.next = head
  head = node
  return head

DELETE_LAST(head):
  if head == null: return null
  if head.next == null: return null
  prev = head
  while prev.next.next != null:
      prev = prev.next
  prev.next = null
  return head
```

**Past KTU question:** Explain the structure of a doubly linked list and its insertion at the beginning and at the end.

Each node has prev, data and next. At the beginning: `node.next = head; node.prev = null; if head: head.prev = node; head = node`. At the end: traverse to the last node (or keep a tail pointer), then `last.next = node; node.prev = last; node.next = null`.

## Stacks

A stack is LIFO: push and pop at the top. Array implementation uses a top index.

**Past KTU question:** Write an algorithm to implement push and pop operations for stacks using arrays.

```
PUSH(S, top, x):
  if top == MAX-1: overflow
  top = top + 1
  S[top] = x
  return top

POP(S, top):
  if top == -1: underflow
  x = S[top]
  top = top - 1
  return x, top
```

**Past KTU question:** Describe the process of reversing a string using a stack.

Push each character of the string onto the stack; then pop until empty. Since the stack is LIFO, the characters come out in reverse order. Example: "abc" → push a, b, c → pop c, b, a → "cba". Time O(n), space O(n).

**Past KTU question:** Apply the infix-to-postfix algorithm to (A+(B*C-(D/E^F)*G)*H).

Algorithm: output operands; push operators, popping those with higher or equal precedence; parentheses override.

Result: `A B C * D E F ^ / G * - H * +` (check by evaluating).

## Queues

A queue is FIFO: enqueue at the rear, dequeue at the front. A linear array queue wastes space, so a circular queue is used, with front and rear indices modulo capacity.

**Past KTU question:** Define the properties of a circular queue and how to check whether it is full.

Properties: the array is reused circularly; the queue is empty when front == rear (with onesentinel conventions) and full when (rear + 1) % capacity == front. Keeping one slot free distinguishes full from empty; alternatively maintain a count. Enqueue: `rear = (rear+1)%N; Q[rear] = x`. Dequeue: `front = (front+1)%N; x = Q[front]`.

## Postfix evaluation

**Past KTU question:** Write an algorithm for evaluating a postfix expression and evaluate an example.

```
for each token:
  if operand: push value
  else: b = pop; a = pop; push(a op b)
result = pop
```

For `2 3 + 4 *`: push 2, 3 → 2+3 = 5 → push 4 → 5*4 = 20. The same stack method handles the past question expression once its values are substituted.

## Quick self-check

1. Worst-case cost of inserting at the front of a linked list? Answer: O(1).
2. What condition shows an empty circular queue with a sentinel slot? Answer: front == rear.
3. Convert `A+B*C` to postfix. Answer: `A B C * +`.
