# OBJECT ORIENTED PROGRAMMING (CST281) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces Java and object-oriented thinking: program structure and the JVM, data types, arrays, strings and Vector, operators and control flow, functions, classes, abstract classes and interfaces, core OOP concepts, and objects, methods, constructors and access modifiers.

## Structure of a Java Program and the Java Environment
A Java program is a collection of classes; execution begins at `public static void main(String[] args)`, where `static` allows invocation without an object. Source files (`.java`) are compiled with `javac` to `.class` bytecode and run with `java`, from the command line or an IDE. Packages organise classes; `import` brings them into scope.

## Java Compiler and the Java Virtual Machine
`javac` translates Java source into platform-independent bytecode. The JVM executes it (interpreting or JIT-compiling) and provides class loading, memory management (heap for objects, stack for frames) and garbage collection.

## Primitive Data Types, Wrapper Types, Casting and Autoboxing
Primitives are byte, short, int, long, float, double, char and boolean. Wrapper classes (Integer, Double, Character...) turn primitives into objects. Widening conversion is automatic (int → long); narrowing needs an explicit cast ((int) 3.7 → 3). Autoboxing converts int ↔ Integer automatically and unboxing does the reverse (beware unboxing null).

## Arrays, Strings and the Vector Class
An array holds fixed-size elements of one type: `int[] a = new int[5]`. Strings are immutable objects with methods like length(), substring() and equals(); StringBuilder is used for mutable text. Vector is a growable, synchronised array-like collection (add, get, remove). Use equals() rather than == to compare strings.

## Operators and Operator Precedence
Java offers arithmetic (+ − * / %), bitwise (& | ^ ~ << >> >>>), relational (< > <= >= == !=), boolean logical (&& || !), assignment (= += ...), and the ternary (?:) operator. Precedence runs from unary and multiplicative, through additive, relational and logical operators, to assignment. Short-circuit evaluation means && and || may skip the right operand.

## Control Statements and Functions
Selection: if, if-else, switch. Iteration: for, enhanced for, while, do-while. Jump: break, continue, return. A function (method) declares return type, name and parameters; overloading is resolved by signature.

## Command Line Arguments and Variable Length Arguments
`String[] args` captures command-line arguments passed after the class name: `java Main 10 20` gives args[0]="10", args[1]="20" (parse them). Varargs (`int... nums`) accepts zero or more values and is accessed inside the method as an array; it must be the last parameter.

## Classes, Abstract Classes and Interfaces
A class bundles fields and methods; conventions are PascalCase for classes, camelCase for methods and variables, UPPER_CASE for constants. An abstract class can declare abstract methods and may hold state; it cannot be instantiated. An interface declares a contract (methods, constants, default methods) and supports multiple inheritance of type. A class extends one class but implements many interfaces.

## OOP Concepts and the Procedural versus Object-Oriented Paradigm
Abstraction exposes what matters and hides detail; encapsulation protects state behind methods; inheritance reuses and specialises behaviour; polymorphism lets one reference behave differently depending on the actual object. Procedural programming centres on functions and data flow; OOP on objects combining state and behaviour, favouring modularity and reuse.

## Microservices
Microservices split an application into small, independently deployable services communicating over the network (HTTP/REST, messaging). Each owns its data. They enable independent scaling and deployment, at the cost of network complexity, data consistency and operational overhead.

## Objects, References, Methods, Constructors, Access Modifiers and this
`Student s = new Student();` creates an object and binds a reference. Constructors initialise objects, share the class name, have no return type and can be overloaded; the default constructor disappears once any is declared. Access modifiers: private, package-private, protected, public. `this` points to the current object, resolving shadowed fields and chaining constructors.

## Quick self-check
1. What is the difference between == and equals() for strings? == compares references; equals() compares content.
2. When can an abstract class be instantiated? Never directly - only a concrete subclass is instantiated.
3. What does autoboxing do? Automatically converts between primitives and their wrapper classes, e.g. int to Integer.
