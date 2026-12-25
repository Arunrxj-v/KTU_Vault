# Object Oriented Programming (MR363) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers exception handling, Java library string handling and multithreaded programming - three pillars of robust Java applications.

## Exception handling
An exception is an abnormal event at runtime. Throwable has two branches: Error (serious, usually unrecoverable, e.g. OutOfMemoryError) and Exception. Checked exceptions (subclasses of Exception except RuntimeException) must be declared or handled - e.g. IOException, SQLException. Unchecked exceptions (RuntimeException subclasses such as NullPointerException, ArithmeticException, ArrayIndexOutOfBoundsException) need not be. The try block encloses risky code, catch clauses handle exceptions, and finally always executes (cleanup). Multiple catch clauses are matched in order, and nested try statements allow inner and outer handling. throw raises an exception explicitly; throws declares it in a method signature. try-with-resources closes resources automatically.

## String handling - constructors and operations
Strings are objects of class String and are immutable. Constructors: String(), String(String), String(char[]), String(byte[]) and others. Key methods: length(), charAt(i), substring(begin, end), indexOf/ lastIndexOf, equals() and equalsIgnoreCase() (== compares references, not contents), compareTo(), concat(), replace(), toUpperCase()/toLowerCase(), trim(), split(). Special operations include the + concatenation operator and the intern pool. Mutable alternatives are StringBuilder and StringBuffer (thread-safe).

## Multithreaded programming
A thread is the smallest executable unit of a process; Java supports concurrent threads within one program. The Java thread model has priorities, daemon threads and the thread states (new, runnable, blocked/waiting, terminated). Every program starts with the main thread, created by the JVM when main() begins. Threads can be created in two ways: extend Thread and override run(), or implement Runnable and pass it to a Thread constructor - the Runnable approach is preferred since Java allows only one superclass. Multiple threads are created by instantiating several thread objects and calling start(), which schedules run().

## Synchronization and thread control
Concurrent access to shared data causes race conditions. Synchronization is achieved with the synchronized keyword (on a method or a block), using an object's monitor - only one thread at a time holds the lock. wait(), notify() and notifyAll() coordinate threads and must be called from within a synchronized context. Suspending, resuming and stopping threads used Thread.suspend(), resume() and stop(), all deprecated because they can leave objects in an inconsistent state; modern code uses flags plus wait/notify, or interrupt(), and join() to wait for a thread to finish.

## Quick self-check
1. What is the difference between checked and unchecked exceptions? - Checked must be handled or declared; unchecked (RuntimeException) need not be.
2. Does == compare string contents? - No, it compares references; use equals() for contents.
3. Why is Runnable preferred over extending Thread? - It leaves the class free to extend another class.
