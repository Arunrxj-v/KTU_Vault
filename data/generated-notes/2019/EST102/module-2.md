# PROGRAMMING IN C (EST102) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module extends C from single values to collections: one- and two-dimensional arrays, user-defined types, and strings. It also introduces two classic algorithms, sequential search and bubble sort, which are first programmed naturally on arrays.

## Single-dimensional arrays
An array is a fixed-size collection of elements of the same type stored contiguously.
```c
int a[10];                 /* definition: 10 ints */
int b[5] = {1, 2, 3, 4, 5}; /* initialisation */
int c[] = {10, 20, 30};     /* size inferred = 3 */
```
Elements are accessed by index from 0 to n-1: `a[0]` is the first, and the last is `a[n-1]`. C does not check bounds, so `a[10]` in a 10-element array is undefined behaviour. A loop is the normal way to read, process and print arrays:
```c
for (i = 0; i < n; i++)
    sum += a[i];
```

## Enumerated data type and typedef
```c
enum day {MON, TUE, WED, THU, FRI};   /* MON=0, TUE=1, ... */
typedef unsigned long ulong;          /* ulong is now a synonym */
typedef enum {OFF, ON} state;
```
Enumerations give meaningful names to integer constants and improve readability; `typedef` creates aliases for types, which is especially useful for structures.

## Two-dimensional arrays
```c
int m[3][4];           /* 3 rows, 4 columns */
int p[2][3] = {{1,2,3}, {4,5,6}};
```
Stored in row-major order. Access with nested loops: `m[i][j]` is row i, column j.
**Matrix processing** programs typically include:
- Matrix addition: `C[i][j] = A[i][j] + B[i][j]`
- Matrix multiplication: `C[i][j] = Σk A[i][k] * B[k][j]` (requires columns of A = rows of B)
- Transpose: `T[j][i] = A[i][j]`

## Sequential (linear) search
Scan the array until the key is found:
```c
pos = -1;
for (i = 0; i < n; i++)
    if (a[i] == key) { pos = i; break; }
```
Time is O(n); it works on unsorted data.

## Bubble sort
Repeatedly compare adjacent elements and swap them if out of order; after each pass the largest remaining element "bubbles" to the end.
```c
for (i = 0; i < n-1; i++)
    for (j = 0; j < n-1-i; j++)
        if (a[j] > a[j+1]) {
            t = a[j]; a[j] = a[j+1]; a[j+1] = t;
        }
```
Time is O(n²) worst case; it is simple and stable but inefficient for large n.

## Strings
A string is a `char` array ending with the null character `'\0'`.
```c
char s[20] = "hello";
char t[] = {'h','i','\0'};
scanf("%19s", s);      /* reads a word */
printf("%s", s);
gets(...) is unsafe - prefer fgets(s, sizeof s, stdin);
```
Library functions from `<string.h>`: `strlen(s)` length, `strcpy(d, s)` copy, `strcat(d, s)` concatenate, `strcmp(a, b)` compare (0 if equal), `strchr(s, c)` find character, `strstr(s, sub)` find substring.

**String matching** (naive): for each start position i in the text, compare the pattern character by character; report i if all match.
```c
for (i = 0; i <= strlen(text) - strlen(pat); i++) {
    for (j = 0; pat[j] && text[i+j] == pat[j]; j++)
        ;
    if (!pat[j]) printf("found at %d\n", i);
}
```

**Exam tip:** Matrix multiplication, string palindrome and bubble sort are repeatedly asked as write-a-program questions; memorise the loop skeleton and boundary conditions (`n-1-i`).

## Quick self-check
1. **What is the index range of `int a[10]`?** 0 to 9; accessing a[10] is out of bounds.
2. **Why is `strcmp` needed instead of `==` for strings?** `==` compares addresses of arrays, while `strcmp` compares characters until they differ or the strings end.
3. **What is the time complexity of bubble sort?** O(n²) in the worst and average case.
