# PROGRAMMING IN C (EST102) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers C's most powerful features: pointers, which hold addresses and enable dynamic data structures and efficient function calls, and file handling, which lets programs store data permanently. Mastering both is essential for real systems programming.

## Pointers
```c
int x = 10, *p;
p = &x;          /* p stores the address of x */
printf("%d", *p); /* 10 - dereference */
```
- **Declaration:** `int *p;` means p is a pointer to int.
- **Operations:** address-of `&`, dereference `*`, assignment, comparison, pointer arithmetic. `p+1` advances by `sizeof(int)` bytes, not one byte.
- **Passing a pointer to a function** lets the function modify the caller's data:
```c
void swap(int *a, int *b) { int t = *a; *a = *b; *b = t; }
swap(&x, &y);
```
- **Accessing array elements using pointers:** `a[i]` is equivalent to `*(a + i)`:
```c
for (p = a; p < a + n; p++) printf("%d ", *p);
```
- **Processing strings using pointers:** e.g. a copy loop:
```c
while (*s != '\0') *d++ = *s++;
```
- **Pointer to pointer:** `int **pp = &p;` - used for arrays of strings and for modifying a pointer inside a function.
- **Array of pointers:** `char *names[] = {"Ravi", "Anu"};` - each element points to a string.
- **Pointer to function:** `int (*fp)(int, int) = add;` then `fp(2,3)` - enables callbacks and tables of operations.
- **Pointer to structure:** `struct student *sp; sp->roll` - the usual way to pass large records efficiently.

## Dynamic memory allocation
From `<stdlib.h>`:
- `malloc(n)`: allocates n bytes, uninitialised.
- `calloc(n, size)`: allocates and zero-initialises.
- `realloc(p, n)`: resizes an existing block.
- `free(p)`: releases memory.
```c
int *arr = malloc(n * sizeof(int));
if (!arr) { /* handle failure */ }
free(arr);
```
Always check for NULL and free what you allocate to avoid leaks. Dynamic allocation allows arrays whose size is known only at run time and structures such as linked lists.

## Files in C
A file is a sequence of bytes stored on disk; `FILE *` is the stream handle. Types: text files (readable characters, lines) and binary files (raw bytes, e.g. `.dat`, `.exe`).
```c
FILE *fp = fopen("data.txt", "r");   /* modes: r, w, a, r+, w+, a+, b */
if (!fp) { perror("data.txt"); return 1; }
fclose(fp);
```
**Reading/writing:**
```c
fprintf(fp, "%d %s\n", n, name);   /* formatted text write */
fscanf(fp, "%d %s", &n, name);      /* formatted text read */
fputc('A', fp);  c = fgetc(fp);     /* characters */
fputs("line\n", fp);  fgets(buf, 80, fp); /* lines */
```
**Processing files:** a common pattern is a read loop that checks for EOF:
```c
while (fscanf(fp, "%d", &n) == 1) sum += n;
```
The return value of `fscanf` is 1 for a successful conversion, so it also detects malformed input.

**Random access functions:** `fseek(fp, offset, SEEK_SET/SEEK_CUR/SEEK_END)` moves the file position; `ftell(fp)` returns it; `rewind(fp)` goes to the start. These let you jump to a record directly.
```c
fseek(fp, i * sizeof(rec), SEEK_SET);
```
**Block I/O:** `fread(buf, size, count, fp)` and `fwrite(buf, size, count, fp)` transfer binary records efficiently:
```c
struct student s;
fread(&s, sizeof s, 1, fp);
fwrite(&s, sizeof s, 1, fp);
```
They return the number of items actually transferred, which is 0 at end of file.

**Exam tip:** Write the full file-processing program skeleton - open, check NULL, loop, close - and always mention error checking; marks are lost for missing `fopen` checks.

## Quick self-check
1. **What is the difference between `p = &x` and `*p = x`?** The first stores the address; the second stores the value of x into the location pointed to.
2. **Why must dynamically allocated memory be freed?** C has no garbage collector, so unreleased blocks are lost for the program's lifetime (a memory leak).
3. **What does `fseek(fp, 0, SEEK_END)` followed by `ftell(fp)` return?** The size of the file in bytes.
