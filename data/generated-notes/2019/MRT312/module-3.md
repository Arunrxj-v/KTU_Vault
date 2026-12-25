# Object Oriented Programming (MRT312) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers error handling with exceptions, Java's String library, and multithreaded programming. It emphasizes the exception hierarchy, try/catch constructs, string operations, thread creation and synchronization.

## Exception handling: types and constructs
An exception is an abnormal event that disrupts normal program flow.
- Checked exceptions must be declared or handled (e.g., `IOException`, `SQLException`); unchecked exceptions (`RuntimeException` subclasses such as `NullPointerException`, `ArithmeticException`) need not be.
- `try` encloses risky code; `catch` handles specific exception types; `finally` always executes (cleanup).
- Multiple catch clauses are ordered from most specific to most general.
- Nested `try` statements let inner handlers manage local errors while outer handlers catch the rest.
- `throw` raises an exception explicitly; `throws` declares it in a method signature.
**Exam tip:** Catch the subclass before the superclass, or the code will not compile.

## String handling
`String` objects are immutable sequences of characters.
- Constructors: `new String()`, `new String(char[])`, `new String("text")`.
- `length()`, `charAt(i)`, `substring(a, b)`, `indexOf`, `equals`, `compareTo`, `concat`, `replace`, `toUpperCase`, `trim`, `split`.
- Special operations: concatenation with `+`, string literals interned in the pool.
- `StringBuilder`/`StringBuffer` are mutable and preferred for repeated modification.
**Exam tip:** Compare strings with `equals()`, never `==` (which compares references).

## Multithreaded programming: the Java thread model
A thread is a lightweight unit of execution sharing the process's memory.
- Thread states: new, runnable, blocked/waiting, terminated.
- The main thread is created when the program starts; it may spawn others.
- Threads share objects, so synchronization is needed to protect shared data.
- Benefits: responsiveness and parallel work; risks: race conditions and deadlock.

## Creating threads
There are two standard ways to create a thread.
- Extend `Thread` and override `run()`, then call `start()`.
- Implement `Runnable` and pass it to a `Thread` constructor; preferable because Java allows only single inheritance.
- `start()` creates a new call stack and invokes `run()`; calling `run()` directly executes in the current thread.
- `join()` waits for a thread to finish; `sleep()` pauses it; `isAlive()` checks its state.
**Exam tip:** Always call `start()`, not `run()`, to get true concurrency.

## Creating multiple threads and synchronization
Multiple threads may run concurrently and interfere.
- Each thread has its own stack but shares heap objects.
- Race conditions arise when threads read-modify-write shared state without coordination.
- `synchronized` methods or blocks acquire an object's monitor, allowing one thread at a time.
- `wait()`, `notify()` and `notifyAll()` coordinate threads inside synchronized code.
- Deadlock occurs when threads wait on each other's locks in a cycle.
**Exam tip:** A classic example is two threads incrementing a shared counter; without synchronization the result is less than expected.

## Suspending, resuming and stopping threads
Thread lifecycle control has evolved.
- `suspend()`, `resume()` and `stop()` are deprecated because they can leave objects in inconsistent states or cause deadlock.
- Modern practice: use a flag checked by the thread, `interrupt()` with `InterruptedException`, and `join()` for orderly termination.
- `wait()` releases the monitor; `sleep()` does not.
- Daemon threads do not prevent JVM exit.
**Exam tip:** Explain why `stop()` is unsafe: it can release locks mid-update, and note the cooperative alternative.

## Quick self-check
1. Which exceptions must be declared or handled? Answer: Checked exceptions.
2. How do you compare two strings by content? Answer: With `equals()`.
3. Which block always executes? Answer: The `finally` block.
