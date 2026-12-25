# Database Management Systems (ITT206) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers database design quality and transaction reliability. It explains functional dependencies and normal forms, then the ACID properties, serializability and recoverability of schedules, concurrency control with two-phase locking, and recovery techniques after failures.

## Normalization (1NF, 2NF, 3NF)
Normalisation removes redundancy and update anomalies by decomposing relations.
- **1NF:** every attribute is atomic - no repeating groups or multivalued attributes.
- **2NF:** 1NF plus every non-prime attribute is fully functionally dependent on the whole candidate key (no partial dependency).
- **3NF:** 2NF plus no transitive dependency - for every FD X → A, either X is a superkey or A is prime. (BCNF strengthens 3NF: X must be a superkey.)
- Decomposition should be **lossless-join** and **dependency-preserving**.
- Example: `Enroll(roll, dept, dept_head)` has `dept → dept_head`, a transitive dependency; split into `Enroll(roll, dept)` and `Dept(dept, dept_head)`.

**Exam tip:** Show the closure of a candidate key and classify each FD before naming the normal form.

## Functional Dependencies & Inference
A functional dependency X → Y holds when two tuples agreeing on X must agree on Y.
- **Armstrong's axioms:** reflexivity (if Y ⊆ X then X → Y), augmentation (X → Y ⇒ XZ → YZ), transitivity (X → Y, Y → Z ⇒ X → Z).
- **Derived rules:** union, decomposition, pseudotransitivity.
- **Closure X⁺:** all attributes determined by X - used to test superkeys and FDs.
- A **canonical (minimal) cover** has a single attribute on each right side, no redundant attribute on left sides, and no redundant FDs.

## Transaction Processing & ACID Properties
A transaction is a logical unit of work - a sequence of operations that must be all-or-nothing.
- **Atomicity:** all changes are done or none (handled by recovery).
- **Consistency:** a transaction moves the database from one consistent state to another.
- **Isolation:** concurrent transactions do not see each other's partial effects (handled by concurrency control).
- **Durability:** committed changes survive failures (handled by logging and stable storage).

## Serializability & Recoverability of Schedules
A schedule is a serializable ordering of operations from concurrent transactions.
- **Conflict serializability:** build a precedence graph on conflicting operations (read-write, write-read, write-write); the schedule is conflict-serializable iff the graph has no cycle.
- **View serializability** is more general but harder to test.
- A schedule is **recoverable** if no transaction commits until every transaction whose data it read has committed.
- It is **cascadeless** if a transaction reads only committed data, and **strict** if it neither reads nor writes uncommitted data - strict schedules simplify recovery.

## Concurrency Control (Two-Phase Locking)
Two-phase locking (2PL) guarantees conflict serializability:
- **Growing phase:** a transaction may acquire locks but release none.
- **Shrinking phase:** once it releases a lock it may acquire none.
- Variants: **basic 2PL**, **conservative 2PL** (lock all first), **strict 2PL** (hold all exclusive locks until commit - avoids cascading rollback), **rigorous 2PL**.
- Deadlock may occur; handle it by prevention (wait-die, wound-wait), detection (wait-for graph) or timeout.
- Lock upgrades (shared → exclusive) and multiple granularity locks (intention locks) are practical refinements.

## Database Recovery (Deferred & Immediate Update)
Recovery restores the last consistent state after a failure using logs (`<T, X, old, new>` records) and checkpoints.
- **Deferred update:** updates are written only after commit; redo committed transactions, undo nothing - no cascading rollback, but buffers hold changes longer.
- **Immediate update:** updates are written during execution; undo uncommitted transactions and redo committed ones.
- **Shadow paging** keeps a page table switched atomically at commit.
- The **write-ahead log** rule requires log records on stable storage before the corresponding data pages are written.

## Failures in Transaction Systems
Failure classes: transaction failures (logical error, deadlock), system crashes (memory lost, disk intact), media failures (disk lost - restore from backup and redo the log), and communication or node failures in distributed systems. Idempotent redo/undo and checkpoints make recovery efficient.
