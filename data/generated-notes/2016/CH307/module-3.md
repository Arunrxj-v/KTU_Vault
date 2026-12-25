# Computer Programming in C++ (CH307) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Functions structure a program into reusable units, pointers give direct access to memory, and dynamic allocation lets programs size data at run time. This module covers function mechanisms, pointers and the `new`/`delete` operators.

## Functions
**Definition:** a named block of code that performs a task, optionally returning a value.

Key concepts:
- **Declaration (prototype)** before use; **definition** provides the body.
- **Call by value** copies arguments; **call by reference** passes aliases so the function can modify the caller's variables.
- **Default arguments:** `void f(int x = 5);`
- **Function overloading:** same name with different parameter lists (compile-time polymorphism).
- **Inline functions:** expanded at the call site to save call overhead.
- **Recursion:** a function calling itself (factorial, Fibonacci).

Example:
```cpp
int add(int a, int b) { return a + b; }
void swap(int &a, int &b) { int t = a; a = b; b = t; }
```
Key point: reference parameters are the C++ alternative to pointer parameters for output values.

## Pointers
**Definition:** a variable that stores the memory address of another variable.

```cpp
int x = 10;
int *p = &x;   // p holds the address of x
cout << *p;    // dereference -> 10
*p = 20;       // changes x
```
Key points:
- `&` gives an address; `*` dereferences.
- Pointer arithmetic moves by the size of the pointed type.
- A pointer can point to an object; use `ptr->member` or `(*ptr).member`.
- Null pointers (`nullptr`) must be checked before dereference.
- Arrays decay to pointers; `a[i]` is equivalent to `*(a + i)`.

Example with objects:
```cpp
class Point { public: int x, y; void show() { cout << x << "," << y; } };
Point p1; p1.x = 3; p1.y = 4;
Point *ptr = &p1;
ptr->show();
```
**Past KTU question:** Define a class of your choice with private data members and public member functions. Use pointers to point to the objects of the class and access the members.

## Dynamic memory allocation
- `new` allocates memory on the heap and returns a pointer.
- `delete` frees a single object; `delete[]` frees an array.
- Failing to delete causes a memory leak; deleting twice is undefined behaviour.

```cpp
int n; cin >> n;
float *a = new float[n];
for (int i = 0; i < n; i++) cin >> a[i];
delete[] a;
```
**Past KTU question:** Write a C++ program to dynamically allocate a float type array using the new operator and remove the allocated memory using the delete operator.

**Exam tip:** always pair `new` with `delete` (or `new[]` with `delete[]`) on every path, including error paths.

## References vs pointers
- A reference (`int &r = x;`) is an alias, must be initialised, and cannot be reseated; a pointer can be reassigned and can be null.
- References are used for operator overloading and pass-by-reference; pointers are used for dynamic allocation and data structures.

## Quick self-check
1. Differentiate call by value and call by reference.
   - By value passes a copy; by reference passes an alias so the original can be modified.
2. What does `delete[] a;` do?
   - Frees the array allocated by `new[]`.
3. Give the pointer equivalent of `a[i]`.
   - `*(a + i)`.
