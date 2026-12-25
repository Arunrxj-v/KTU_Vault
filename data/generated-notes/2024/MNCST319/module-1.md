# Python for Artificial Intelligence (MNCST319) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the core of Python programming: control flow with selection and iteration, the built-in container types, functions with arguments and return values, and the concise lambda form. These constructs are the grammar for every later AI library you will use.

## Selection structures
- `if condition:` runs a block only when the condition is true.
- `if ... else` chooses between two branches; `elif` chains conditions:
```python
score = 72
if score >= 90:
    grade = "A"
elif score >= 60:
    grade = "P"
else:
    grade = "F"
```
- Indentation defines blocks - Python uses whitespace, not braces.
- Conditions combine comparisons with and, or and not; non-empty strings and lists are truthy.
- **Exam tip:** `=` assigns while `==` compares; mixing them is the classic error.

## Iteration structures
- `for` iterates over any iterable:
```python
for i in range(2, 101, 2):
    print(i)
```
- `while` repeats while a condition holds - use it when the number of passes is unknown.
- `range(start, stop, step)` excludes stop.
- `break` exits the loop; `continue` skips the rest of the iteration; a loop `else` runs when no break occurred.
- Nested loops handle tables, patterns and matrix work.

## Using built-in functions and modules
- Built-ins: len, sum, min, max, sorted, abs, round, enumerate, zip, map, filter.
- Import modules: `import math` then math.sqrt(2); `from math import pi`; `import numpy as np`.
- Standard-library essentials for AI work: math, random, statistics, json, os.
- Write your own module by saving a .py file and importing it.

## Working with lists, tuples, sets and dictionaries
- **List** `[1, 2, 3]`: ordered and mutable - append, extend, insert, remove, pop, sort, slicing `a[1:3]`.
- **Tuple** `(1, 2)`: ordered and immutable - good for fixed records and as dictionary keys.
- **Set** `{1, 2}`: unordered, unique elements - union, intersection, difference; removes duplicates.
- **Dictionary** `{"a": 1}`: key-value pairs - keys must be hashable; get, keys, values, items.
```python
counts = {}
for word in ["ai", "ml", "ai"]:
    counts[word] = counts.get(word, 0) + 1
```
- Choose a list for order, a set for membership and a dict for lookup.

## Functions: arguments and return values
```python
def power(base, exp=2):
    """Return base raised to exp."""
    return base ** exp
```
- Positional and keyword arguments; default values are evaluated once, so avoid mutable defaults like `[]`.
- `*args` collects extra positional arguments and `**kwargs` extra keyword arguments.
- `return` sends a value back (several values as a tuple) or None if omitted.
- Functions create scope: local variables disappear after the call.

## Lambda functions
- `lambda args: expression` creates a small anonymous function:
```python
square = lambda x: x * x
pairs = sorted(data, key=lambda p: p[1])
```
- Lambda bodies are single expressions, not statements.
- Common with map, filter, sorted key and pandas apply.
- **Exam tip:** Use def when the logic needs several statements; lambda is for short inline callables.

## Quick self-check
1. What is the difference between a list and a tuple? - Lists are mutable; tuples are immutable.
2. How do you get the index and value in a loop? - `for i, v in enumerate(items):`
3. What does `lambda x: x + 1` return? - A function that adds 1 to its argument.
