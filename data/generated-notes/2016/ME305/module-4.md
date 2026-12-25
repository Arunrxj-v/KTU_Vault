# Computer Programming & Numerical Methods (ME305) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces object-oriented programming in C++: classes and objects, access control, friend functions, initialisation, and inheritance between base and derived classes. The syllabus note says no programming questions on this module appear in the university exam, but the concepts support the numerical-method programs.

## Classes and objects
**Definition:** a class is a user-defined type that bundles data members and member functions; an object is an instance of a class.

```cpp
class Complex {
private:
    double re, im;
public:
    Complex(double r = 0, double i = 0) : re(r), im(i) {}
    double magnitude() const { return sqrt(re*re + im*im); }
};
```

- **Data members** store the object's state; **member functions** define its behaviour.
- **Access specifiers:** `private` (default; accessible inside the class and friends), `public` (accessible everywhere), `protected` (class and derived classes).
- **Member access:** through an object with `.` and through a pointer with `->`.
- **Class objects** can be arrays, pointers, members of other classes and arguments by value or reference.
- **Predefined classes** (`string`, `vector`, `ostream`) show the same principles.
- **Initialisation:** constructors initialise objects; the member-initialiser list is preferred; a copy constructor copies from another object; destructors release resources.

**Exam tip:** encapsulation hides representation behind a public interface - the class invariant is maintained by member functions, not by outside code.

## Friend declarations
A `friend` function or class may access private and protected members. Friendship is granted by the class, is not inherited, and is not reciprocal - use it for operators or tightly coupled helpers, not as a default.

## Inheritance
**Definition:** inheritance creates a derived class that reuses and extends a base class.

```cpp
class Base { public: void f(); };
class Derived : public Base { public: void g(); };
```

- **Base class** (superclass) and **derived class** (subclass).
- **Access modes:** public inheritance preserves access levels; protected and private inheritance restrict them.
- **Constructor order:** base constructor runs before derived members, and the derived destructor runs before the base destructor.
- **Function overriding** with `virtual` enables polymorphism - the call is resolved at run time for pointers/references.

## Simple programs
- A `Student` class with data members and `display()` function.
- A `BankAccount` class with deposit/withdraw and a private balance.
- `Shape` base class with `area()` overridden by `Circle` and `Rectangle`.

## Quick self-check
1. *Differentiate a class and an object.* A class is the type/blueprint; an object is an instance with its own state.
2. *What is a friend function?* A non-member function granted access to a class's private members.
3. *What is the constructor order in inheritance?* Base constructor first, then derived members, then the derived constructor body.
