# Operating Systems (CST206) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Concurrent processes must coordinate access to shared state. This module builds synchronization from the ground up - locks, spin locks, semaphores and reader-writer locks - then treats deadlock and starvation, ending with the dining philosophers as a worked design problem.

## Basic principles of synchronization
A **race condition** arises when the result depends on the interleaving of unsynchronized accesses. The **critical section** is the code that touches shared data and must satisfy: mutual exclusion, progress, and bounded waiting. Instructions such as `load`/`store` are not atomic at the level of a whole read-modify-write, which is why hardware primitives are needed.

## Locks and spin locks
A lock provides `acquire()` and `release()` around a critical section.

- **Test-and-set** atomically sets a word to 1 and returns its old value. A spin lock loops until the returned value was 0.
- **Compare-and-swap** atomically compares a word with an expected value and, if equal, replaces it. It is more flexible (can build counters and queues).
- **Spin locks** busy-wait: fine for very short critical sections on multicores, wasteful if a lock is held long.

**Using queues - sleeping instead of spinning:** the lock owner keeps a wait queue; an unsuccessful acquirer parks itself (`park`) and the releaser unparks (`unpark`) exactly one waiter. This avoids burning CPU but adds context-switch cost.

**Exam tip:** explain the trade-off between spinning and sleeping - hold time versus wake-up latency.

## Semaphores
A semaphore is an integer with two atomic operations: `wait`/`P` (decrement; block if negative) and `signal`/`V` (increment; wake a waiter). A **binary semaphore** (0/1) acts as a mutex; a counting semaphore limits N users.

**Producer/consumer (bounded buffer):** semaphores `empty = N`, `full = 0`, `mutex = 1`.
```
producer: wait(empty); wait(mutex); put(item); signal(mutex); signal(full);
consumer: wait(full);  wait(mutex); get();      signal(mutex); signal(empty);
```
Reversing `wait(empty)` and `wait(mutex)` can deadlock - a classic viva question.

**Reader-writer locks:** any number of readers or one writer; writer priority avoids writer starvation.

## Linux kernel synchronization
Linux offers spin locks (short, non-sleeping critical sections), semaphores (sleepable), mutexes (binary, owner-tracked), rwlocks, completion variables and RCU. Rule of thumb: never sleep while holding a spin lock (no interrupt context), and prefer the smallest primitive that fits.

## Deadlock and starvation
Four necessary conditions: **mutual exclusion, hold and wait, no preemption, circular wait**.

- **Prevention:** break one condition (all-or-nothing allocation, preemption, ordered locks).
- **Avoidance:** banker's algorithm checks each request against a safe state.
- **Detection and recovery:** build a wait-for graph, look for a cycle, then kill or roll back victims.
- **Starvation:** a process waits indefinitely while others proceed; aging or fair queues fix it.

**Dining philosophers:** five philosophers, five forks. Deadlock-free solutions include asymmetric fork order, a semaphore allowing four eaters, or a state monitor that permits eating only when both neighbours are not. Each must also avoid starvation, e.g. through fairness in the monitor.

## Quick self-check
1. Name the four necessary deadlock conditions. Mutual exclusion, hold and wait, no preemption, circular wait.
2. What is the difference between a spin lock and a semaphore? A spin lock busy-waits without sleeping; a semaphore can block the caller.
3. Why can swapping the first two `wait` calls deadlock the producer/consumer? A producer may hold `mutex` while waiting for `empty`, blocking consumers from removing items.
