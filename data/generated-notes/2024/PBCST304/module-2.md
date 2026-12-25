# Object Oriented Programming (PBCST304) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deepens object-oriented Java: polymorphism through overloading and overriding, static and final members, inner classes, and inheritance with constructor chaining and dynamic method dispatch.

## Method overloading
Multiple methods with the same name but different parameter lists (number, type or order) - resolved at compile time (static polymorphism).
- Return type alone cannot distinguish overloads.
- Constructors can also be overloaded.
- Example: add(int,int) and add(double,double) - the compiler picks by argument types.
**Exam tip:** Explain compile-time resolution and contrast it with overriding (runtime).

## Objects as parameters, returning objects, recursion
- Objects are passed by reference value: the callee can mutate the object's fields but cannot reassign the caller's reference.
- Methods can return objects - useful for factory-style methods.
- Recursion: a method calling itself with a smaller input, requiring a base case (e.g., factorial, Fibonacci, tree traversal).
**Exam tip:** Distinguish "pass by value of the reference" from true pass-by-reference - a common conceptual trap.

## Static members and final variables
- static fields and methods belong to the class, not instances; accessed as ClassName.member; static methods cannot use this or instance fields directly.
- final variable: value assigned once (a constant if static final); final reference cannot be reassigned but the object may still be mutated.
**Exam tip:** Give a static counter example (counting instances) - it shows the shared-state idea concretely.

## Inner classes
A class declared inside another class, with access to the outer class members.
- Member inner class, static nested class, local class and anonymous class.
- Anonymous classes are handy for one-shot listeners or interface implementations.
**Exam tip:** Mention that an inner class instance implicitly holds a reference to the outer instance.

## Inheritance: super class, sub class and types
Inheritance lets a subclass reuse and extend a superclass (IS-A relationship), declared with extends.
- Types: single, multilevel, hierarchical; Java supports these through classes, while multiple inheritance of behaviour is achieved with interfaces.
- super accesses the parent's members and constructors - super(...) must be the first statement in a constructor.
- protected members are visible to subclasses (even in other packages) - not to the rest of the world.
- Constructor calling order: superclass constructor runs before subclass constructor (and static initializers run once at class loading).
**Exam tip:** Trace constructor output for a three-level hierarchy - a very frequent exam snippet.

## Method overriding and dynamic method dispatch
- Overriding: subclass supplies a method with the same signature as the superclass - resolved at runtime based on the actual object type.
- Rules: cannot reduce visibility, cannot throw broader checked exceptions, covariant return types allowed.
- Dynamic method dispatch: a superclass reference to a subclass object invokes the subclass version - the basis of runtime polymorphism.
- Example: Animal a = new Dog(); a.sound() calls Dog.sound().
**Exam tip:** Contrast overloading (same class, compile time) with overriding (subclass, runtime) in one table.

## Using final with inheritance
- final method: cannot be overridden.
- final class: cannot be subclassed (e.g., String).
- final variable: cannot be reassigned.
**Exam tip:** Explain why String is final - immutability and security.

## Quick self-check
1. **Which polymorphism is resolved at runtime?** Overriding, via dynamic method dispatch.
2. **What runs first, superclass or subclass constructor?** The superclass constructor.
3. **What does a static method lack?** Access to this and instance members.
