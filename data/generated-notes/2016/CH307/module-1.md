# Computer Programming in C++ (CH307) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
C++ is a general-purpose language that adds object-oriented features to C. This module introduces the object-oriented programming model, its advantages over procedural programming, and the basic structure of a C++ program.

## Procedural vs object-oriented programming
**Procedural programming (POP)** organises a program around functions and the sequence of operations on shared data. **Object-oriented programming (OOP)** organises it around objects that combine data and the functions that operate on them.

Advantages of OOP over POP:
- **Encapsulation:** data and methods are bundled, protecting data from accidental modification.
- **Data hiding:** private members are inaccessible from outside the class.
- **Inheritance:** code reuse and extension of existing classes.
- **Polymorphism:** one interface, many implementations.
- **Modularity and maintainability:** objects map naturally to real-world entities, so large programs are easier to design, test and modify.
- In POP, data is often global and functions can change it freely; in OOP access is controlled.

**Past KTU question:** Justify OOP over procedural-oriented programming, giving the advantages of OOP over POP.

**Exam tip:** define each pillar (encapsulation, inheritance, polymorphism, abstraction) with one line of C++ evidence.

## Basic OOP concepts
- **Class:** a blueprint or user-defined data type containing data members and member functions.
- **Object:** an instance of a class with its own copy of the data members.
- **Encapsulation:** wrapping data and methods together.
- **Abstraction:** exposing only essential features.
- **Inheritance:** a derived class acquires the members of a base class.
- **Polymorphism:** the same function name behaves differently through overloading or overriding.

Example:
```cpp
class Student {
    private:
        int roll;
    public:
        void setRoll(int r) { roll = r; }
        int getRoll() { return roll; }
};
Student s; s.setRoll(7);
```

## Structure of a C++ program
```cpp
#include <iostream>
using namespace std;
int main() {
    cout << "Hello";
    return 0;
}
```
Key points:
- `#include` brings in header files; `main` is the entry point.
- Input/output uses `cin >>` and `cout <<` with operators overloaded for streams.
- Namespaces avoid name clashes; `using namespace std;` is common in small programs.
- C++ is case-sensitive and statements end with semicolons.

## Compilation model
Source code (.cpp) → preprocessor → compiler → object file (.o) → linker → executable. Header files declare interfaces, and separate compilation allows large projects to build incrementally.

## Quick self-check
1. Name the four pillars of OOP.
   - Encapsulation, abstraction, inheritance and polymorphism.
2. Give one advantage of OOP over POP.
   - Data hiding protects objects from unintended modification, improving reliability.
3. What is the difference between a class and an object?
   - A class is the blueprint; an object is an instance created from it.
