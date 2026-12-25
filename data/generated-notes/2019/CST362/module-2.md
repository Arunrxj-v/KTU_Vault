# Programming In Python (CST362) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from language basics to program design: string and file processing, functions and recursion, and Python's core collections (lists, tuples, sets, dictionaries). It stresses choosing the right data structure for a problem.

## Strings and Text Files
- Strings are immutable sequences; access characters by index `s[i]` and substrings by slicing `s[start:stop:step]`.
- Common methods: `upper`, `lower`, `strip`, `split`, `join`, `find`, `replace`, `startswith`, `isdigit`.
- Strings and number systems: `int("1A", 16)` converts hexadecimal text to 26; `bin`, `oct`, `hex` convert back.
- A simple encryption example is the Caesar cipher, `''.join(chr((ord(c)-65+k)%26+65) for c in text)`, which illustrates character arithmetic.
- **Text files:** `with open(path) as f:` then `f.read()`, `f.readline()`, or iterate line by line; `with` closes the file even on error. Use `'w'` to overwrite, `'a'` to append.
- A text-analysis case study counts words, finds unique tokens, and builds a frequency table.

## Design with Functions
- A function packages a computation: `def name(params): ... return value`; parameters are local names bound at each call.
- Functions are **abstraction mechanisms** - the caller needs to know what the function does, not how.
- **Top-down design** decomposes a big problem into smaller subproblems, each implemented and tested separately.
- **Recursive functions** call themselves on a smaller input with one or more base cases, e.g. `fact(n) = 1 if n == 0 else n*fact(n-1)`; the call stack must terminate.
- A program's **namespace** maps names to objects; local names vanish when the function returns, global names persist. Use parameters instead of mutating globals.
- **Higher-order functions** take or return functions: `map`, `filter`, `sorted(key=...)`, and lambdas.

## Lists
- Lists are mutable sequences: `append`, `extend`, `insert`, `remove`, `pop`, `sort`, `reverse`.
- Indexing, slicing and negative indices behave like strings, but slices can be assigned: `a[1:3] = [9, 9]`.
- A list of lists represents matrices and tables: `matrix[i][j]`.
- **Searching:** `in` is linear; binary search needs a sorted list and is O(log n). **Sorting:** `list.sort()` (in place) or `sorted()` (new list), both O(n log n) in practice.
- **List comprehension:** `[x*x for x in nums if x % 2 == 0]` builds a list concisely.

## Tuples and Sets
- Tuples are immutable sequences, often used for records: `point = (3, 4)`; unpack with `x, y = point`.
- Because they are immutable and hashable (when elements are), tuples can be dictionary keys.
- Sets are unordered collections of unique elements: `add`, `discard`, and operations `|` (union), `&` (intersection), `-` (difference), `^` (symmetric difference).
- Sets give O(1) average membership tests and remove duplicates: `set(words)`.

## Dates and Times
- `import datetime`; `datetime.date.today()`, `datetime.datetime.now()`, and `timedelta` for differences and arithmetic.
- Format with `strftime("%Y-%m-%d")` and parse with `strptime`.
- A list case study: storing dated records as tuples and sorting them by date field.

## Dictionaries
- A dictionary maps hashable keys to values: `d = {"a": 1, "b": 2}`.
- Operations: `d[key]` access (raises `KeyError` if absent), `d.get(key, default)`, `d[key] = value`, `del d[key]`, `key in d`, `d.keys()`, `d.values()`, `d.items()`.
- Traverse with `for k, v in d.items():`.
- **Reverse lookup:** find the key for a value by scanning items, or build an inverted dictionary.
- Dictionaries underlie frequency counts (`counts[word] = counts.get(word, 0) + 1`) and fast lookups.

## Case Study - Data Structure Selection
- Use a list for ordered, indexable data that may change; a tuple for fixed records; a set for membership and deduplication; a dictionary for key-based lookup or counting.
- The choice affects both correctness (mutability, ordering) and performance (O(1) lookup versus O(n) scan).

## Quick self-check
1. Why can a tuple be a dictionary key while a list cannot? - Tuples are immutable and hashable; lists are mutable and unhashable.
2. What does `d.get(k, 0)` do when `k` is absent? - It returns the default `0` instead of raising `KeyError`.
3. When should a set replace a list? - When order does not matter and fast membership or uniqueness is needed.
