# Programming in C (GXEST204) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the aggregate and text data types of C: one- and two-dimensional arrays, enumerated types, typedef, and strings with their library functions. It includes the classic algorithms for matrix processing, sequential search and bubble sort.

## Single-dimensional arrays
An **array** is a collection of elements of the same type stored in contiguous memory, accessed by index starting at 0.
- Definition: `int marks[50];` allocates 50 integers.
- Initialization: `int a[5] = {1, 2, 3, 4, 5};` (remaining elements become 0).
- Access: `marks[i]`, where i ranges from 0 to n-1.
- Arrays are not bounds-checked - going out of range is undefined behaviour.

## Enumerated data type and type definition
- `enum day {MON, TUE, WED};` creates named integer constants (0, 1, 2 by default); `enum day d = WED;`.
- `typedef unsigned long size_t;` creates a new name for an existing type; e.g. `typedef struct Node Node;` simplifies declarations.

## Two-dimensional arrays
`int m[3][4];` is a 3×4 matrix - an array of 3 rows, each a 4-element array.
- Initialization: `int m[2][3] = {{1,2,3},{4,5,6}};`
- Access: `m[i][j]` for row i, column j.
- Loops: outer over rows, inner over columns.
Matrix processing programs:
- **Addition:** C[i][j] = A[i][j] + B[i][j] (same dimensions).
- **Multiplication:** C[i][j] = Σk A[i][k] · B[k][j] (columns of A = rows of B).
- **Transpose:** T[j][i] = A[i][j].

## Searching and sorting
- **Sequential (linear) search:** scan each element until a match; O(n).
```c
for (i = 0; i < n; i++)
    if (a[i] == key) { pos = i; break; }
```
- **Bubble sort:** repeatedly compare adjacent elements and swap if out of order; after pass k the largest k elements are in place; O(n²) worst case, O(n) when already sorted with a flag.

## Strings
A **string** in C is a character array ending with the null character `'\0'`.
- Declaration: `char s[20];` or `char s[] = "hello";` (size 6 including `'\0'`).
- Reading: `scanf("%s", s)` stops at whitespace; `fgets(s, 20, stdin)` reads a whole line; `gets` is unsafe and deprecated.
- Displaying: `printf("%s", s)` or `puts(s)`.
String library functions (`#include <string.h>`):
- `strlen(s)` - length excluding `'\0'`.
- `strcpy(d, s)` - copy; `strncpy` - bounded copy.
- `strcat(d, s)` - concatenate.
- `strcmp(a, b)` - 0 if equal, negative/positive if a < b / a > b.
- `strstr(h, n)` - find substring; `strchr` - find character.
**String matching program:** compare each position of the text with the pattern using `strncmp`, or use `strstr` directly.
**Exam tip:** Always reserve space for the terminating `'\0'`; forgetting it is the classic string bug.

## Quick self-check
1. Index of the first element of an array? — 0.
2. Complexity of bubble sort in the worst case? — O(n²).
3. What does `strcmp` return for equal strings? — 0.
