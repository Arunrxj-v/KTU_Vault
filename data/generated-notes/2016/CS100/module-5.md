# Computer Programming (CS100) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers foundational algorithms - sorting and searching - along with two lower-level topics: scope rules and storage classes, which determine a variable's visibility and lifetime, and bit-wise operations, which manipulate data at the bit level. These topics frequently appear together in exam questions about program behaviour and efficiency.

## Sorting and searching
Sorting arranges data in order; searching locates a value within data.

- Bubble sort: repeatedly compare adjacent elements and swap if out of order. After pass k, the k largest items are in place. Time O(n^2), space O(1), simple but slow.
- Selection sort: for each position i, find the minimum of the remaining elements and swap it into i. Time O(n^2), but only O(n) swaps.
- Linear search: scan from the first to the last element until found. Works on unsorted data, O(n).
- Binary search: on sorted data, compare the middle element and discard half the remaining range. O(log n) - requires sorted input.

Algorithm sketch for binary search:

```
low = 0; high = n-1
while low <= high:
    mid = (low + high) / 2
    if a[mid] == key: found
    else if a[mid] < key: low = mid + 1
    else: high = mid - 1
```

**Exam tip:** Always state that binary search needs sorted data, and be able to trace one pass of bubble sort on a small array.

## Scope rules and storage classes
Scope decides where a name is visible; storage class decides lifetime and default value.

- `auto` (default for locals): exists only inside the block, undefined initial value.
- `static`: local static keeps its value between calls; file-scope static limits linkage to the file.
- `extern`: declares a variable defined elsewhere, extends visibility across files.
- `register`: requests a CPU register (a hint only).
- Block scope, function scope, file scope: a local shadows a global with the same name.

Example: a `static int count;` inside a function increments across calls, unlike `auto`.

**Exam tip:** Tabulate the four storage classes by keyword, storage, initial value and lifetime - a very common part-A question.

## Bit-wise operations
Bit-wise operators work on the binary representation of integers.

- `&` AND, `|` OR, `^` XOR, `~` complement, `<<` left shift, `>>` right shift.
- Masking: `x & 1` tests the least significant bit (odd/even); `x & (1 << k)` tests bit k.
- Setting/clearing/toggling: `x | (1 << k)`, `x & ~(1 << k)`, `x ^ (1 << k)`.
- Shifts: `x << k` multiplies by 2^k; `x >> k` divides by 2^k (implementation-defined for negative values).
- XOR swap: `a ^= b; b ^= a; a ^= b;` exchanges two values without a temporary.

**Exam tip:** Practice writing functions to count set bits or check whether a number is a power of two (`x && !(x & (x - 1))`) - classic bit-twiddling questions.

## Quick self-check
1. Which sorting algorithm performs at most O(n^2) comparisons but O(n) swaps? - Selection sort.
2. What is the time complexity of binary search and its precondition? - O(log n) on sorted data.
3. What is the value of a local `static int` on the second call? - It retains the value from the previous call; it is initialized once to zero.
