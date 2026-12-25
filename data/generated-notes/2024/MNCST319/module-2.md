# Python for Artificial Intelligence (MNCST319) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from procedural code to object-oriented Python - classes, objects, encapsulation, inheritance, polymorphism and abstract classes - and ends with exception handling, the skill that makes programs robust.

## Objects, classes, methods and instance variables
- A **class** is a blueprint; an **object** (instance) is concrete data built from it.
- Instance variables hold per-object state (`self.name`); methods are functions defined in the class that operate on instances.
```python
class Student:
    def __init__(self, name):
        self.name = name
```
- `self` is the first parameter of instance methods and refers to the object.
- Class variables are shared by all instances, while instance variables belong to one object.

## Constructor, accessors and mutators
- `__init__` is the constructor, called automatically on creation; `__str__` and `__repr__` control printing.
- **Accessors** (getters) read attributes; **mutators** (setters) change them, often with validation:
```python
def set_age(self, age):
    if age < 0:
        raise ValueError("age must be non-negative")
    self.age = age
```
- Convention: `_name` is protected/internal and `__name` triggers name mangling for stronger encapsulation.
- `@property` turns an accessor into an attribute-like interface.

## Inheritance
- A subclass reuses and extends a parent class: `class Dog(Animal):`
- `super().__init__(...)` calls the parent constructor.
- Types: single, multiple, multilevel, hierarchical and hybrid - Python supports multiple inheritance through the MRO (method resolution order, C3).
- Override a method by redefining it in the subclass; call the parent version with super().

## Polymorphism and abstract classes
- **Polymorphism:** the same call works for different types - `animal.speak()` runs the appropriate version per object (duck typing: if it has the method, it works).
- Method overloading in the classic sense is not supported; use default arguments or `*args`. Operator overloading uses dunder methods (`__add__`, `__eq__`).
- **Abstract classes:** from abc import ABC, abstractmethod:
```python
class Shape(ABC):
    @abstractmethod
    def area(self): ...
```
- ABCs cannot be instantiated until all abstract methods are implemented - they define an interface contract.

## Exceptions: handling single and multiple exceptions
```python
try:
    x = int(input("n: ")) / 0
except ZeroDivisionError:
    print("cannot divide by zero")
except (ValueError, TypeError) as e:
    print("bad input:", e)
else:
    print("ok", x)
finally:
    print("done")
```
- try/except/else/finally: else runs when no exception occurred; finally always runs (cleanup).
- `except (A, B)` handles several exception types in one block; order except clauses from most specific to most general.
- `raise` re-raises or raises a new exception; custom exceptions subclass Exception.
- **Exam tip:** Never use a bare `except:` that hides everything; catch what you can handle.

## Quick self-check
1. What does `__init__` do? - Initialises a new object's attributes when it is created.
2. How does Python support multiple inheritance? - Through the MRO, which orders the parent classes; `super()` follows it.
3. What is the purpose of `finally`? - A block that always executes, for cleanup, whether or not an exception occurred.
