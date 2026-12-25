# Computer Programming & Numerical Methods (ME305) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces pointers and parameter passing, then applies programming to classic computational tasks: factorial, series evaluation, sorting, searching and matrix multiplication.

## Pointers
**Definition:** a pointer is a variable that stores the memory address of another variable.

```cpp
int x = 10;
int *p = &x;   // p holds the address of x
cout << *p;    // dereference: prints 10
```

- `&` is the address-of operator; `*` is the dereference (indirection) operator.
- Pointers enable dynamic memory (`new`/`delete`), linked data structures and efficient array access - an array name decays to a pointer to its first element.
- Pointer arithmetic advances by the size of the pointed-to type.
- Dangers: uninitialised (wild) pointers, dangling pointers and memory leaks.

## Call by value and call by reference
- **Call by value:** the function receives a copy; changes do not affect the caller.
- **Call by reference:** the function receives a reference (or pointer) to the original; changes are visible to the caller.

```cpp
void swap(int &a, int &b) { int t = a; a = b; b = t; }
```

**Exam tip:** use references for large objects (no copying) and when the function must modify its arguments; use value when a local copy is intended.

## Program preparation
- **Factorial:** iterative `f = f*i` for `i = 1..n`, or recursive `n * fact(n-1)`; watch overflow for large `n`.
- **Infinite series:** accumulate terms until a tolerance is met, e.g. \(e^x = 1 + x + x^2/2! + x^3/3! + \dots\); use a term recurrence to avoid repeated power/factorial computation.
- **Sorting:** bubble sort compares adjacent elements and swaps (O(n^2)); selection sort finds the minimum and places it; insertion sort builds a sorted prefix - all simple and O(n^2), while quicksort/mergesort are O(n log n).
- **Searching:** linear search scans all elements O(n); binary search halves a sorted array O(log n).
- **Matrix multiplication:** \(C_{ij} = \sum_k A_{ik}B_{kj}\) - three nested loops, O(n^3) for square matrices; dimensions must agree (columns of A = rows of B).

**Exam tip:** binary search requires a sorted array - state this assumption in the exam.

## Quick self-check
1. *What does `*p` mean?* Dereference - the value stored at the address held by pointer `p`.
2. *Differentiate call by value and call by reference.* Value passes a copy; reference passes an alias to the original variable.
3. *What is the complexity of binary search and its precondition?* O(log n), on a sorted array.
