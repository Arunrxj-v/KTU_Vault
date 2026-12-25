# Computer Programming in C++ (CH307) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Classes are the heart of C++, and inheritance and polymorphism let related classes share and specialise behaviour. This module covers class mechanics, constructors and destructors, inheritance types, and virtual functions.

## Classes and objects
- Access specifiers: `private` (default for class), `protected`, `public`.
- Member functions defined inside the class are implicitly inline; `::` defines them outside.
- Objects are created on the stack or with `new` on the heap.
- `this` is a pointer to the invoking object.

## Constructors and destructors
- **Constructor:** same name as the class, no return type, runs at object creation. Types: default, parameterised, copy.
- **Destructor:** `~ClassName()`, runs automatically when the object goes out of scope; used to release resources.
- Initialiser lists: `Point(int a, int b) : x(a), y(b) {}`.

Key point: if a class allocates with `new`, the destructor should `delete` it (RAII principle).

## Inheritance
A derived class inherits members of a base class according to access specifiers.

Types:
- **Single:** one base, one derived.
- **Multilevel:** A → B → C.
- **Multiple:** a class inherits from several bases.
- **Hierarchical:** many classes from one base.
- **Hybrid/virtual:** diamond solved by virtual base classes.

Multilevel example:
```cpp
class Test { public: int a; };
class Mid : public Test { public: int b; };
class Leaf : public Mid { public: int c; };
int main() { Test t; Mid m; Leaf l; l.a = 1; l.b = 2; l.c = 3; }
```
**Past KTU question:** Use a C++ program to implement multilevel inheritance using three classes inherited from Test. Create objects of all the three classes.

Key point: constructors run base-first, destructors run derived-first.

## Polymorphism
**Definition:** the ability of the same interface to behave differently.

- **Compile-time (static):** function overloading, operator overloading.
- **Run-time (dynamic):** virtual functions resolved through a base-class pointer or reference.

A virtual function is declared `virtual` in the base and may be overridden in derived classes. A **pure virtual function** (`virtual void f() = 0;`) makes the class abstract - it cannot be instantiated and forces derived classes to implement it.

```cpp
class Shape { public: virtual void area() = 0; };
class Circle : public Shape { public: void area() { cout << "pi r^2"; } };
Shape *s = new Circle(); s->area();  // calls Circle::area
```
**Past KTU question:** Explain the concept of Virtual and Pure Virtual Functions with the help of examples.
**Past KTU question:** Give an example code to illustrate how a base class pointer can be used to call a function in a derived class.
**Past KTU question:** Explain the concept of polymorphism.

**Exam tip:** emphasise that a non-virtual function is bound by the static type of the pointer, while a virtual function is bound by the dynamic type of the object.

## Operator overloading
Operators can be redefined for user-defined types, e.g. `Complex operator+(const Complex &c)`. At least one operand must be a user-defined type; `::`, `.`, `.*`, `?:` and `sizeof` cannot be overloaded.

## Quick self-check
1. What is the order of constructor calls in inheritance?
   - Base class constructor first, then derived class.
2. Differentiate virtual and pure virtual functions.
   - A virtual function has a base implementation that may be overridden; a pure virtual has no implementation (= 0) and makes the class abstract.
3. Which inheritance type creates the diamond problem?
   - Multiple/hybrid inheritance, solved with virtual base classes.
