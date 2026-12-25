# Computer Programming (CS100) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces user-defined data types - structures, unions and enumerations - and C's most powerful feature, pointers. It then combines the two: arrays of pointers, pointers to structures, and example programs that use them together. Structures let you group related data of different types, while pointers let you refer to memory directly and pass data efficiently.

## Structure, union and enumerated data types
Structures, unions and enums extend the type system beyond the basic types.

- Structure: `struct student { char name[20]; int roll; float mark; };` groups members of different types; each member has its own storage. Access with the dot operator `s.roll`, or `->` through a pointer.
- Union: `union value { int i; float f; };` - all members share the same storage; only one is valid at a time, and its size is that of the largest member.
- Enumeration: `enum day { MON, TUE, WED };` gives named integer constants starting from 0 (MON=0, TUE=1...), useful for readable switch cases.
- Structures can be nested, copied by assignment, passed to and returned from functions - but not compared with `==`.

**Exam tip:** Compare structure vs union in a table (memory, member access, size) - a standard exam question.

## Pointers
A pointer is a variable that stores the address of another variable.

- Declaration: `int *p;` - `p` holds an address of an `int`.
- `&x` gives the address of `x`; `*p` dereferences - it fetches the value stored at that address.
- Pointer arithmetic (`p+1`, `p++`) advances by the size of the pointed-to type.
- `NULL` is the value of a pointer that points nowhere; always check before dereferencing.
- Dynamic memory via `malloc`/`calloc`/`free`: `int *a = malloc(n * sizeof(int));`.

**Exam tip:** Be able to trace a short program using `*p` and `p` - pointer diagrams are frequently asked.

## Array of pointers and structures with pointers
Pointers and aggregates combine naturally.

- `int *arr[5];` is an array of 5 integer pointers - each element can point to a different integer.
- `char *names[] = {"Ann", "Bob"};` is a classic array of string pointers; `names[i]` is a `char *`.
- A pointer to a structure: `struct student *ps = &s;` then `ps->roll` is equivalent to `(*ps).roll`.
- Linked self-referential structures: `struct node { int data; struct node *next; };` - the basis of linked lists and trees.
- Arrays of structures holding pointers combine both: `struct student *list[50];`.

**Exam tip:** Explain why `ps->member` is clearer than `(*ps).member`, and how an array of pointers lets strings of different lengths share one array.

## Example programs using pointers and structures
Typical applications tie the concepts together.

- Swapping two integers through pointers: `void swap(int *a, int *b) { int t = *a; *a = *b; *b = t; }`.
- Reading records into an array of structures and printing them through a pointer loop.
- Building a singly linked list: create nodes with `malloc`, link with `next`, traverse with a `while (p != NULL)` loop.
- Counting string length manually: `while (*s++) n++;` - shows pointer walking.

**Exam tip:** Practice writing the swap function and a simple linked-list insertion - both are high-yield program questions.

## Quick self-check
1. What is the size of `union u { int i; char c[10]; };`? - 10 bytes (the largest member), assuming int is 4 bytes.
2. What does `*(p + 2)` mean for `int *p`? - The value at the address 2 integers beyond `p`, i.e. `p[2]`.
3. How do you access member `x` of a structure through a pointer `q`? - `q->x`, equivalent to `(*q).x`.
