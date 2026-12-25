# Computer Programming in C++ (CH307) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Real programs need to read and write data that persists beyond execution. This module covers C++ stream classes and file handling, including text and binary files, followed by a brief look at exceptions and templates that make such programs robust and reusable.

## Streams and stream classes
A **stream** is an abstraction for a flow of bytes between a program and a device. The class hierarchy:
- `ios` - base class with state flags.
- `istream` / `ostream` - input and output.
- `ifstream` - input file stream.
- `ofstream` - output file stream.
- `fstream` - input and output file stream.
- `stringstream` - in-memory string streams.

Header files: `<iostream>` for console, `<fstream>` for files, `<sstream>` for strings, `<iomanip>` for formatting.

Key manipulators: `endl`, `setw`, `setprecision`, `fixed`.

**Past KTU question:** Explain the various Stream classes for file operation.

## File operations
Typical modes: `ios::in`, `ios::out`, `ios::app`, `ios::binary`, `ios::trunc`.

Steps: declare a stream object → open (or use the constructor) → read/write → close.

```cpp
ofstream fout("data.txt", ios::app);
fout << "Hello" << endl;
fout.close();
```

Checking state: `if (!fin) cout << "open failed";`

Key points: `getline` reads a whole line; `eof()` detects end of file; binary files use `write()` and `read()` with `reinterpret_cast<char*>`.

## Example: employee file
```cpp
struct Employee { int id; float salary; };
Employee e[2] = {{101, 25000.5}, {102, 30000.0}};
ofstream fout("employee.dat", ios::binary | ios::out);
fout.write((char*)&e, sizeof(e));
fout.close();

ifstream fin("employee.dat", ios::binary | ios::in);
Employee r;
while (fin.read((char*)&r, sizeof(r))) cout << r.id << " " << r.salary << endl;
fin.close();
```
**Past KTU question:** Write a C++ program to get employee id and salary of an Employee of a Water Treatment Chemical Company from the user and store these details into a file called employee.dat. Also read the details from the file and display the data.

**Exam tip:** always close files and check open failure; examiners award marks for both.

## Exceptions
Exception handling separates error detection from normal logic:
```cpp
try { throw runtime_error("bad input"); }
catch (const exception &e) { cout << e.what(); }
```
Key points: `try` protects code, `throw` raises, `catch` handles by type. Stack unwinding destroys local objects, so destructors release resources safely. Standard exception classes derive from `std::exception`.

## Templates and STL introduction
- **Function template:** `template <class T> T max(T a, T b) { return a > b ? a : b; }`
- **Class template:** `template <class T> class Stack { ... };`
- Instantiated at compile time - a form of generic programming.
- The Standard Template Library provides `vector`, `list`, `map`, `set`, `string` and algorithms like `sort`.

Key point: templates give type-safe reuse without run-time cost, but can increase code size.

## Quick self-check
1. Name the stream classes used for file input and output.
   - `ifstream` for input, `ofstream` for output, `fstream` for both.
2. What is the purpose of the `ios::app` mode?
   - Opens the file for output and appends data at the end without truncating.
3. How does exception handling improve reliability?
   - It separates error handling from normal flow and guarantees unwinding/cleanup of local objects.
