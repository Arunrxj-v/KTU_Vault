# Computer Programming (CS100) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers C's compound data structures: one-dimensional and multi-dimensional arrays, and strings. It then applies them to classic matrix operations. Arrays give contiguous storage of many values under one name, and strings are simply character arrays ending in the null character - the foundation for later work with pointers and functions.

## Arrays and strings
An array is a collection of elements of the same type stored in consecutive memory locations, accessed by index.

- Declaration: `int a[10];` - the size must be a constant expression in classic C; indices run from `0` to `n-1`.
- Initialization: `int a[5] = {1, 2, 3};` fills the rest with zeros; omit the size to let the compiler count: `int a[] = {1, 2, 3};`.
- Access is O(1) via `a[i]`, internally `*(a + i)`; there is no bounds checking, so out-of-range indices are undefined behaviour.
- Strings are `char` arrays terminated by `'\0'`: `char s[20] = "hello";` uses 6 bytes including the terminator.
- String library functions in `string.h`: `strlen`, `strcpy`, `strcat`, `strcmp` - they all rely on the null terminator.

**Exam tip:** Remember that `a` decays to a pointer to its first element when passed to functions, and that `strcmp` returns 0 when strings are equal - a frequent trap.

## Two-dimensional arrays and matrix operations
A two-dimensional array is an array of arrays, conceptually a table with rows and columns.

- Declaration: `int m[3][4];` - 3 rows, 4 columns; stored row-major in memory.
- Initialization: `int m[2][3] = {{1,2,3}, {4,5,6}};`.
- Nested loops traverse it: `for (i = 0; i < r; i++) for (j = 0; j < c; j++) ...`.
- Passing to a function requires the column size: `void show(int m[][4], int rows)`.

Classic matrix operations:

1. Matrix addition/subtraction - same dimensions, element-wise.
2. Matrix multiplication - `C[i][j] = Σk A[i][k] * B[k][j]`, valid when columns of A equal rows of B.
3. Transpose - swap `m[i][j]` with `m[j][i]`.
4. Trace/sum of diagonal - `m[i][i]` when square.

**Exam tip:** Write the triple-loop multiplication program from memory - it is the most frequently asked matrix question.

## Quick self-check
1. How many bytes does `char s[] = "hello";` occupy? - 6 - five characters plus the null terminator `'\0'`.
2. Why is `strcmp` preferred over `==` for strings? - `==` compares addresses/pointers, while `strcmp` compares characters lexicographically and returns 0 when equal.
3. When is matrix multiplication of A and B defined? - When the number of columns of A equals the number of rows of B.
