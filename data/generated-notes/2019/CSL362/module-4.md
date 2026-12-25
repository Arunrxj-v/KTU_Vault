# Programming In Python (CSL362) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from procedural code to object-oriented design: defining classes, creating objects, and structuring programs with inheritance, polymorphism, abstract classes and interfaces. It ends with exception handling, the mechanism that keeps a program running when something goes wrong.

## Objects and Classes
A **class** is a blueprint; an **object** (instance) is a value created from it. `class Student:` defines a new type, and `s = Student()` creates an instance.
- Classes bundle data (attributes) with the operations on that data (methods).
- Each object has its own identity, but shares the class's methods.
- `isinstance(obj, Student)` tests the type; `type(obj)` returns it.

## Methods, Instance Variables and Constructors
- **Methods** are functions defined inside a class; their first parameter `self` refers to the instance.
- **Instance variables** are attributes stored per object, usually created as `self.name = ...`.
- **Constructor** `__init__(self, ...)` runs automatically when an object is created and initialises its state.

```python
class Counter:
    def __init__(self):
        self.count = 0
    def increment(self):
        self.count += 1
```

## Accessors and Mutators
An **accessor** (getter) returns state without changing it, e.g. `get_count()`. A **mutator** (setter) changes state, e.g. `set_count(n)` or `increment()`.
- They hide representation details behind a stable interface.
- Python conventionally uses properties (`@property`) to make access look like attribute reads.
- Keeping attributes private by convention (`_count`) discourages outside modification.

**Exam tip:** Be ready to explain why accessors/mutators are preferred to direct attribute access - encapsulation and easier maintenance.

## Data-Modelling Examples
Modelling real entities as classes - a `BankAccount` with balance and deposit/withdraw methods, a `Book` with title and author, a `Point` with x and y - shows how state and behaviour stay together. Two objects of the same class hold independent state, while the class holds shared behaviour.

## Inheritance and Polymorphism
- **Inheritance:** `class SavingsAccount(BankAccount)` reuses the parent's attributes and methods; the child can add or override methods. `super()` calls the parent implementation.
- **Polymorphism:** the same method call works across different classes - `shape.area()` computes correctly for `Circle` or `Rectangle` because each class provides its own `area()`.
- **Method overriding** replaces an inherited method; **overloading** in the C++ sense is achieved in Python by default and variable arguments.

## Abstract Classes and Interfaces
An **abstract class** defines an interface but cannot be instantiated; subclasses must implement its abstract methods. In Python this uses the `abc` module:
```python
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self): ...
```
- An **interface** is the pure contract - the set of method signatures an object promises to support.
- Python has no separate `interface` keyword; abstract classes and duck typing fill that role.

## Exceptions
An exception is an object representing an error, raised automatically or with `raise`.
- **Handling a single exception:**
```python
try:
    n = int(input('number: '))
except ValueError:
    print('not a number')
```
- **Handling multiple exceptions:** list several handlers, or use a tuple:
```python
except (ValueError, ZeroDivisionError) as e:
    print('error:', e)
```
- `else` runs when no exception occurred; `finally` always runs (cleanup).
- Unhandled, an exception propagates and terminates the program.

## Quick self-check
1. **What is the difference between a class and an object?** - A class is the blueprint/type; an object is an instance created from it, with its own state.
2. **What does `self` represent?** - The particular instance on which a method was called.
3. **When does `finally` execute?** - Always - whether the try block succeeded, raised, or returned.
