# C Programming (MR201) - Module 5
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Pointers hold addresses, structures group related data, unions share one storage area, and files allow data to persist. These features give C much of its power.

## Pointers
A pointer stores the address of a variable: `int *p = &x;`. The address-of operator & returns an address, and the dereference operator * accesses the value stored there.

```c
int x = 10, *p = &x;
printf("%d", *p);   // 10
*p = 20;            // x becomes 20
```
Pointers are needed for dynamic memory, passing by reference, arrays, strings, linked structures and file handling.

**Past KTU question:** What is the need of pointers in C; differentiate the address-of and value-of operators with examples; initialization of pointer variables.

## Dynamic memory
```c
char *p;
p = (char *) malloc(100);
```
These two statements can be combined:
```c
char *p = (char *) malloc(100);
```
malloc returns void*, which is cast to the required type. free(p) releases the memory.

**Past KTU question:** Can the two statements be combined? Explain with an example.

In DOS-era compilers, near pointers are 2 bytes (within a 64 KB segment), far pointers are 4 bytes (segment + offset), and huge pointers are 4 bytes with normalized segment arithmetic. On modern systems all pointers are the same size.

**Past KTU question:** How many bytes are occupied by near, far and huge pointers?

## Structures
```c
struct student {
    int rollno;
    char name[30];
    float marks;
};
struct student s1 = {1, "Asha", 88.5};
```
Members are accessed with the dot operator, and with -> for a pointer: `struct student *ps = &s1; ps->marks`.

**Past KTU question:** How to declare a structure in C; give the general format; explain structures in detail.

## Unions
A union has one shared storage area, large enough for its largest member, so only one member is valid at a time.
```c
union value { int i; float f; char c; };
union value v;
v.i = 5;      // writing f would overwrite i
```
**Past KTU question:** Explain union in C; how to declare a union; differentiate structure and union; write an example defining a structure inside a union.

Structure vs union: a structure allocates space for all members (sum of sizes plus padding); a union allocates space for the largest member and members overlap.

## Files
A file is a named collection of data on secondary storage, accessed through a FILE pointer:
```c
FILE *fp = fopen("data.txt", "r");
if (fp != NULL) { fgets(line, 100, fp); fclose(fp); }
```
Common modes: "r" read, "w" write (truncates), "a" append, "r+" update. Functions: fopen, fclose, fgetc, fputc, fgets, fputs, fscanf, fprintf, fread, fwrite, feof.

**Past KTU question:** Describe files and their operations; explain the concept of file operations in detail; how to open and close a file in C.

## Quick self-check
1. What does *p give when p is a pointer? - The value at the address stored in p.
2. How much memory does a union occupy? - Enough for its largest member.
3. Which function opens a file? - fopen, which returns a FILE pointer.
