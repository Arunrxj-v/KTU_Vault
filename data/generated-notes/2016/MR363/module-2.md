# Object Oriented Programming (MR363) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies object-oriented programming in Java: classes, objects and methods, constructors, overloading, static and final members, inner classes, inheritance and polymorphism, abstract classes, packages and interfaces.

## Class fundamentals and objects
A class declares fields (data) and methods (behaviour): class Box { double w, h, d; double volume() { return w*h*d; } }. An object is created with new - Box b = new Box(); - which allocates memory on the heap and returns a reference. Fields are accessed with the dot operator (b.w). Variables hold references, so assignment copies the reference, not the object.

## Methods, constructors and the this keyword
Methods have a return type, name and parameter list; void returns nothing. A constructor has the same name as the class, no return type, and initialises the object; it is called by new, and if none is declared a default no-argument constructor is supplied. The this keyword refers to the current object - used to resolve shadowed field names (this.x = x), to chain constructors (this(...)) and to pass the object itself.

## Overloading, objects as parameters and returning objects
Method overloading declares several methods with the same name but different parameter lists (signature differs by number or types). Constructors can also be overloaded. Objects are passed to methods by reference, so a method can modify the caller's object; primitives are passed by value. A method can return an object, e.g. Box grow(Box b) { ... return b; }.

## Static members, final variables and inner classes
Static fields and methods belong to the class, not to any object - one copy shared by all instances; static methods cannot use instance fields directly. final variables cannot be reassigned after initialisation (final int x = 5;). Inner classes are classes declared inside another class; member, local, anonymous and static nested classes exist. Anonymous inner classes are useful for event listeners: new ActionListener() { public void actionPerformed(...) { ... } }.

## Inheritance
Java supports single class inheritance: class Sub extends Super. The subclass inherits accessible fields and methods, adding or overriding them. The super keyword calls the superclass constructor (super(...)) or accesses an overridden method (super.display()). protected members are visible to subclasses and same-package classes. Constructor calling order is superclass first, then subclass. Method overriding replaces the superclass method with the same signature. Every class implicitly extends the Object class, which provides toString(), equals(), hashCode() and getClass(). Abstract classes cannot be instantiated and may declare abstract methods that subclasses must implement. final with inheritance prevents a class from being extended (final class) or a method from being overridden (final method).

## Packages and interfaces
A package groups related classes and controls namespaces (package p1; at the top of the file); import brings classes in. Interfaces declare abstract methods (and constants) that implementing classes must provide: interface Shape { double area(); }. A class implements an interface with implements, and can implement several interfaces - Java's substitute for multiple inheritance. Default and static methods are allowed in interfaces in modern Java.

## Quick self-check
1. What is constructor chaining? - Calling another constructor via this(...) or the superclass constructor via super(...).
2. Can a class extend more than one class in Java? - No; it may implement several interfaces.
3. What does Object class provide? - Common methods such as toString(), equals() and hashCode().
