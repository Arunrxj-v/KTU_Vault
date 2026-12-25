# Computer Programming & Numerical Methods (ME305) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the control structures that give programs decisions and repetition, arrays for handling collections of data, and functions for modular programming in C++.

## Control statements
**Definition:** control statements choose which statements execute and how often.

- **`if`:** executes a block when a condition is true.
- **`if-else`:** chooses between two alternatives; `else if` chains decisions.
- **`switch`:** selects among several constant cases; `break` exits, and falling through cases is a common bug.
- **`for`:** counted repetition - `for (init; condition; update)`.
- **`while`:** entry-controlled repetition - tests before each iteration.
- **`do-while`:** exit-controlled - executes at least once.
- **`break`:** leaves the loop or switch. **`continue`:** skips to the next iteration.

**Exam tip:** choose `for` when the count is known, `while` when the condition is open-ended, and `do-while` when the body must run at least once.

## Arrays
**Definition:** an array is a fixed-size collection of elements of the same type stored in consecutive memory locations.

- **One-dimensional:** `int a[10];` - elements accessed by an index from 0 to 9.
- **Two-dimensional:** `int m[3][4];` - a matrix of rows and columns, stored row-major in C++.
- Initialisation: `int a[5] = {1, 2, 3, 4, 5};`
- Bounds are not checked in C++ - accessing beyond the size is undefined behaviour.

Typical array operations: input/output loops, sum and average, maximum/minimum, searching, sorting and matrix operations.

## Functions
**Definition:** a function is a named, reusable block that takes parameters and may return a value.

```cpp
int add(int a, int b) { return a + b; }
```

- **Function declaration (prototype)** tells the compiler the signature; the **definition** supplies the body.
- **Inline functions:** expanded at the call site, avoiding call overhead for small functions.
- **Function overloading:** several functions with the same name but different parameter lists - resolved by the signature.
- **Default arguments:** trailing parameters may have defaults, used when the call omits them.
- **Recursion:** a function calls itself with a smaller problem and a base case. Example: factorial \(n! = n \times (n-1)!\), with \(0! = 1\).

**Exam tip:** every recursive function needs a base case; otherwise it recurses until the stack overflows.

Recursion versus iteration: recursion is elegant for tree and divide-and-conquer problems but costs stack space; iteration is usually faster and uses constant memory.

## Quick self-check
1. *What is the difference between `while` and `do-while`?* `while` tests before the body; `do-while` tests after, so the body runs at least once.
2. *How is a 2D array stored in C++?* Row by row (row-major order) in contiguous memory.
3. *What is function overloading?* Multiple functions with the same name but different parameter lists.
