# Programming in C (GXEST204) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers C's most powerful features: pointers and dynamic memory, then file handling for persistent data. Pointer diagrams and careful file-mode choices are the key to correct programs here.

## Pointers: declaration and operations
A **pointer** stores the address of another variable: `int *p; int x = 10; p = &x;`
- `&` gives an address; `*` dereferences: `*p` is 10.
- Pointer arithmetic depends on the pointed-to type: `p + 1` advances by `sizeof(int)` bytes.
- Always initialize pointers; a dangling or null pointer must not be dereferenced.

## Pointers with arrays, strings and functions
- An array name is a pointer to its first element: `a[i]` ≡ `*(a + i)`.
- Access array elements by moving a pointer: `for (p = a; p < a + n; p++)`.
- Process strings using `char *s`: `while (*s) { ...; s++; }`.
- **Passing a pointer to a function** allows the function to modify the caller's data (simulated pass-by-reference).
- **Pointer to pointer:** `int **pp = &p;` holds the address of a pointer.
- **Array of pointers:** `char *names[3] = {"Ann", "Bob", "Cid"};`.
- **Pointer to function:** `int (*fp)(int, int) = add; fp(2, 3);`.
- **Pointer to structure:** `struct student *sp = &s1; sp->mark = 90;`.

## Dynamic memory allocation
Memory is requested at run time from the heap (`#include <stdlib.h>`):
- `malloc(n)` - n bytes, uninitialized.
- `calloc(n, size)` - zeroed array.
- `realloc(p, n)` - resize.
- `free(p)` - release; every allocation must be freed exactly once.
```c
int *a = malloc(10 * sizeof(int));
if (a == NULL) exit(1);
free(a);
```
**Exam tip:** Check for NULL and free in the reverse order of allocation to avoid leaks.

## Files: types and operations
A **file** is a stream of bytes stored on disk. C distinguishes **text files** (characters, lines) and **binary files** (raw bytes, e.g. records or images).
- Declare a stream: `FILE *fp;`
- Open: `fp = fopen("data.txt", "r");` modes: `r`, `w`, `a`, `r+`, `w+`, `a+` (add `b` for binary).
- Check: `if (fp == NULL) { /* handle error */ }`
- Close: `fclose(fp);`

## Reading, writing and processing files
- Character I/O: `fgetc`, `fputc`, with `EOF` as the end sentinel.
- Line/format I/O: `fgets`, `fputs`, `fscanf`, `fprintf`.
- Process a file in a loop until EOF:
```c
while ((c = fgetc(fp)) != EOF) putchar(c);
```
- `fseek(fp, offset, SEEK_SET|SEEK_CUR|SEEK_END)` moves the file position.
- `ftell(fp)` returns the current position (easy way to find a file's size).
- `fread(buf, size, count, fp)` and `fwrite(buf, size, count, fp)` transfer whole records - ideal for binary structures.

## Quick self-check
1. What does `*p` mean? — The value stored at the address in p.
2. Which function releases dynamically allocated memory? — free.
3. Difference between fseek and ftell? — fseek moves the file position; ftell reports it.
