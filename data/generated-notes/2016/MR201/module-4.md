# C Programming (MR201) - Module 4
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Arrays store many values of the same type under one name, and this module covers one-dimensional, two-dimensional and multidimensional arrays, their initialization, and typical programs such as reversing, separating odd and even numbers, and checking a symmetric matrix.

## Why arrays
Without arrays, related values need separate variables. An array gives one name with an index, so a loop can process all elements. Elements are stored in contiguous memory, and in C the index starts at 0.

**Past KTU question:** Justify the need of arrays in C.

## One-dimensional arrays
```c
int a[5];                       // declaration
int b[5] = {1, 2, 3, 4, 5};       // compile-time initialization
int c[] = {1, 2, 3, 4, 5};        // size inferred
```
Partial initialization fills the rest with zeros. `int number[5] = {1,2,3}` is valid (size fixed, rest zero), while `int number[] = {1,2,3,4,5,6,7,8}` is valid because the size is inferred. Runtime initialization uses scanf inside a loop.

**Past KTU question:** Is `int number[] = {1,2,3,4,5,6,7,8};` valid? Justify; is `int number[5] = {1,2,3};` valid? Justify; how to initialize a one-dimensional array - give an example; explain runtime array initialization.

Programs:
```c
// print array in reverse
for (i = n - 1; i >= 0; i--) printf("%d ", a[i]);

// separate odd and even
int odd[50], even[50], o = 0, e = 0;
for (i = 0; i < n; i++)
    if (a[i] % 2) odd[o++] = a[i]; else even[e++] = a[i];
```
**Past KTU question:** Write a program to separate odd and even integers into separate arrays; develop a program to print an array in reverse order.

## Two-dimensional arrays
```c
int m[3][3] = {{1,2,3},{4,5,6},{7,8,9}};
```
Nested loops process rows and columns. To print a 10-element row in a 1 x 10 matrix: `int a[1][10] = {10,20,...,90};` and print with a loop. Multidimensional arrays extend the same idea: `int x[2][3][4];` has 24 elements, stored in row-major order.

**Past KTU question:** Describe two-dimensional arrays with an example; explain multidimensional arrays; develop a program to store and print 10, 20, 30, ..., 90 in a matrix.

## Matrix operations
Transpose: `t[j][i] = m[i][j]`. Symmetric check: compare m[i][j] with m[j][i] for all i and j; a square matrix is symmetric when all pairs are equal.
```c
int sym = 1;
for (i = 0; i < n; i++)
  for (j = 0; j < n; j++)
    if (m[i][j] != m[j][i]) sym = 0;
```
**Past KTU question:** Write a program to read a matrix and check whether it is symmetric.

## Strings as arrays
A string is a char array ending with '\0'. Length without library functions:
```c
int len = 0;
while (s[len] != '\0') len++;
```
**Past KTU question:** Write a program to find the length of a string without string-handling functions.

## Quick self-check
1. What is the index of the first array element? - Zero.
2. What is stored in the last element of a string? - The null character '\0'.
3. What happens to uninitialized elements of a partially initialized array? - They are set to zero.
