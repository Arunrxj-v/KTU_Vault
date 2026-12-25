# Programming In Python (CSL362) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers strings and text files, functional decomposition (top-down design, recursion, namespaces, higher-order functions), and the core built-in containers - lists, tuples, sets, dates/times and dictionaries. It ends with a case study on choosing the right data structure.

## Strings and Text Files
A string is an immutable sequence of characters.
- **Accessing characters:** `s[i]` with 0-based indexing; negative indices count from the end (`s[-1]` is the last character).
- **Substrings:** slicing `s[start:stop:step]` returns a new string; `stop` is excluded. `s[::-1]` reverses.
- **Data encryption:** a simple Caesar cipher replaces each character by one shifted in the alphabet; modern practice uses proper ciphers, but the exercise shows how string transformation works.
- **Strings and number systems:** `bin(10)`, `hex(255)`, `int('1010', 2)` convert between representations.
- **String methods:** `upper()`, `lower()`, `strip()`, `split()`, `join()`, `find()`, `replace()` - all return new strings, since strings are immutable.
- **Text files:** `open(name, 'r'/'w'/'a')`, `read()`, `readline()`, `write()`, and `with open(...) as f:` which closes the file automatically.

**Text-analysis case study:** read a file line by line, split into words, count frequencies in a dictionary, and report the most common words.

## Design with Functions
Functions are the main abstraction mechanism: they name a computation, hide details and can be reused.
- **Top-down design:** break the problem into subproblems, solve each with a function, and refine until each piece is simple.
- **Recursive functions:** a function that calls itself on a smaller input, with one or more base cases, e.g. factorial or a binary search.
- **Namespaces:** every module and function has its own namespace; local names disappear when the function returns, global names persist. Shadowing occurs when a local name hides a global one.
- **Higher-order functions:** functions that accept or return other functions - `map`, `filter`, `sorted(key=...)`, and custom wrappers.

**Exam tip:** Explain the benefit of top-down design and be able to sketch a function decomposition for a small program.

## Lists
A list is a mutable, ordered sequence.
- **Basic operations:** indexing, `append`, `insert`, `remove`, `pop`, `extend`, `len`, `in`, `+`, `*`.
- **List of lists:** nested lists model matrices and records; `m[i][j]`.
- **Slicing:** `lst[1:4]`, assignment through slices, `lst[::-1]`.
- **Searching and sorting:** `lst.index(x)`, `x in lst`, `lst.sort()` (in place) and `sorted(lst)` (new list).
- **List comprehension:** `[x*x for x in range(10) if x % 2 == 0]` builds a list from an iterable with optional filtering.

## Tuples, Sets, Dates and Times
- **Tuples:** immutable sequences, often used for fixed records and as dictionary keys; unpacking `a, b = b, a` swaps values.
- **Sets:** unordered collections without duplicates - `add`, `union`, `intersection`, `difference`; useful for membership tests and removing duplicates.
- **Dates and times:** the `datetime` module - `date.today()`, `datetime.now()`, `timedelta` for arithmetic, and `strftime` for formatting.

## Dictionaries
Dictionaries map hashable keys to values.
- **Literals:** `d = {'a': 1, 'b': 2}`.
- **Functions:** `keys()`, `values()`, `items()`, `get(key, default)`, `update()`, `pop()`.
- **Adding and removing keys:** `d['c'] = 3`; `del d['a']`.
- **Accessing and replacing values:** `d[k]` raises `KeyError` when missing; `d.get(k)` returns `None` instead.
- **Traversal:** `for k, v in d.items():`.
- **Reverse lookup:** find a key whose value equals a target by scanning `items()` - dictionaries are optimised for key-to-value lookup, not the reverse.

## Data Structure Selection
Choosing a structure follows the operations a program needs most: lists preserve order and allow duplicates; sets give fast membership and uniqueness; tuples are immutable records; dictionaries give fast lookup by key. The case study matches each requirement to the structure whose operations are cheapest and clearest.

## Quick self-check
1. **Why do string methods return new strings?** - Strings are immutable, so any change must produce a new object.
2. **When is a set better than a list?** - When duplicates are unwanted and fast membership tests matter.
3. **How do you safely read a missing dictionary key?** - Use `d.get(key, default)` instead of `d[key]`.
