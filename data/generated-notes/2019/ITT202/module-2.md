# Principles Of Object Oriented Techniques (ITT202) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Inheritance and polymorphism are what make object-oriented code reusable and extensible. This module covers the types of inheritance, method overriding and dynamic binding, abstract classes and interfaces, and the design trade-offs between inheriting and composing.

## Inheritance

Inheritance creates a new class (derived/child) that acquires members of an existing class (base/parent) with an "is-a" relationship.

Forms of inheritance:
- **Single** - one base.
- **Multilevel** - A -> B -> C.
- **Hierarchical** - several classes derive from one base.
- **Multiple** - a class has more than one base (supported in C++, not in Java/C# for classes).
- **Hybrid** - combination, e.g. multilevel plus multiple.
- **Virtual inheritance** in C++ solves the diamond problem by keeping one shared base subobject.

Key points:
- Access of inherited members depends on `public`/`protected`/`private` inheritance.
- Constructors and destructors are not inherited; base constructors are called explicitly or implicitly.
- Base destructors should be `virtual` when deleting through a base pointer.

**Exam tip:** Draw the diamond hierarchy and explain how virtual inheritance removes the ambiguity of the duplicated base.

## Polymorphism and dynamic binding

**Polymorphism** means one interface, many implementations. It comes in compile-time and run-time forms.

- **Compile-time (static):** function overloading, operator overloading, templates.
- **Run-time (dynamic):** virtual functions in C++/Java, resolved through the vtable at run time.
- **Method overriding:** a derived class redefines a base virtual method with the same signature.
- **Dynamic binding** chooses the override based on the object's actual type, not the pointer's static type.

```cpp
class Shape { public: virtual double area() const = 0; };
class Circle : public Shape { double r; public: double area() const override { return 3.14159*r*r; } };
```

**Exam tip:** Explain the vtable/vptr mechanism or the difference between overloading (compile time) and overriding (run time).

## Abstract classes and interfaces

- An **abstract class** cannot be instantiated and may contain pure virtual methods plus concrete state/behavior.
- An **interface** (Java/C#) declares a contract with no implementation state; C++ approximates it with an abstract class of pure virtual methods.
- Programs should depend on abstractions, not concrete classes.

**Exam tip:** Give the rule: abstract class for shared implementation, interface for a capability contract.

## Composition versus inheritance

- Inheritance is "is-a"; composition is "has-a".
- Composition is more flexible (behavior can change at run time), avoids fragile base classes and is preferred unless true subtyping applies.
- Delegation forwards work to a contained object.

**Exam tip:** A classic question asks you to refactor an inheritance design (e.g. `Stack extends ArrayList`) into composition - explain the violation of encapsulation.

## Quick self-check

1. What is the diamond problem? - Ambiguity when a class inherits the same base through two paths; solved by virtual inheritance.
2. Overloading vs overriding? - Same name different parameters at compile time vs same signature redefined at run time.
3. Why prefer composition? - Looser coupling and easier change than rigid inheritance hierarchies.
