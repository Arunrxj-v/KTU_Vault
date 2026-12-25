# OBJECT ORIENTED PROGRAMMING (EET352) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the features that make Java programs robust and reusable: packages and access control, exception handling and multithreaded programming. It explains how to organise code, how to recover gracefully from errors, and how to run several tasks concurrently with proper synchronisation.

## Packages
- A package groups related classes and interfaces and gives them a namespace.
- Defining: package com.example.app; as the first statement of a source file.
- Importing: import com.example.app.Student; or import java.util.*;
- The directory structure should mirror the package name.
- The default package is used when no package statement is given (discouraged for real projects).

## Access Control
- public: accessible everywhere.
- private: accessible only within the declaring class.
- protected: accessible within the package and by subclasses in other packages.
- Default (no modifier): accessible only within the same package.
- Encapsulation is achieved by making fields private and exposing methods.

**Exam tip:** Draw a table of the four access levels with their visibility ranges.

## Exception Handling
- Checked exceptions must be caught or declared (e.g. IOException, SQLException).
- Unchecked exceptions (RuntimeException subclasses such as NullPointerException, ArithmeticException) are not enforced by the compiler.
- try block contains code that may fail; catch clauses handle specific exception types.
- Multiple catch clauses are checked in order (most specific first).
- Nested try statements allow local handling within an outer handler.

## throw, throws and finally
- throw raises an exception object: throw new IllegalArgumentException("bad value");
- throws declares exceptions a method may propagate: void read() throws IOException.
- finally always executes (unless the JVM exits), typically releasing resources.
- try-with-resources is a modern alternative that closes AutoCloseable resources automatically.
- Custom exceptions extend Exception (checked) or RuntimeException (unchecked).

**Exam tip:** Explain the order of execution when try, catch and finally are all present.

## Multithreaded Programming: Thread Model
- A thread is a lightweight unit of execution sharing the process's memory.
- States: new, runnable, running, blocked/waiting and terminated.
- Benefits: responsive UIs, better CPU utilisation and concurrent server handling.
- Threads share objects, so data races are possible.

## Creating Threads
- Extend the Thread class and override run().
- Implement the Runnable interface and pass it to a Thread constructor (preferred, since it allows extending another class).
- Start a thread with start(), never by calling run() directly.
- Life-cycle control: sleep(), join(), yield() and interrupt().

## Creating Multiple Threads
- Several threads may execute the same runnable, each with its own execution context.
- Thread scheduling is platform dependent; priorities are hints only.
- join() waits for a thread to finish; the main thread can thus wait for workers.
- Thread groups and executors help manage many threads.

## Thread Synchronisation
- Race conditions occur when threads access shared mutable data without coordination.
- The synchronized keyword (on a method or a block) ensures mutual exclusion using a monitor lock.
- wait(), notify() and notifyAll() coordinate producer–consumer style interaction (called while holding the lock).
- Deadlocks arise from circular lock dependencies; avoid them by consistent lock ordering.

**Exam tip:** Explain a producer–consumer example and identify where wait() and notify() are needed.

## Quick self-check
1. Which access modifier restricts a member to its own class? → private.
2. Difference between throw and throws? → throw raises an exception; throws declares it in a method signature.
3. When does finally execute? → Always, after try/catch, unless the JVM exits.
4. Which is preferred: Thread or Runnable? → Runnable, because it keeps the class free to extend another class.
