# Advanced Database Management (221TCS001) - Module 2
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
How to design schemas that avoid redundancy and anomalies, and how the DBMS keeps concurrent transactions correct and durable.
## Functional dependencies and normalization
A functional dependency (FD) X -> Y means X determines Y. Armstrong's axioms (reflexivity, augmentation, transitivity) generate all implied FDs; attribute closure finds candidate keys.
Normal forms:
- **1NF:** atomic attribute values.
- **2NF:** 1NF and no partial dependency on part of a key.
- **3NF:** for every X -> Y, either it is trivial, X is a superkey, or Y is prime.
- **BCNF:** every non-trivial determinant is a superkey.
- **4NF:** no non-trivial multivalued dependencies beyond keys.
Decompositions must be lossless-join and ideally dependency preserving. Denormalization is a deliberate performance trade-off.
**Exam tip:** Compute attribute closures to find keys, then test each FD against BCNF. 3NF synthesis is lossless and dependency preserving; BCNF decomposition may lose dependencies.
## Transactions and ACID
A transaction is a unit of work with Atomicity, Consistency, Isolation and Durability. States are active, partially committed, committed and aborted. A schedule is conflict-serializable iff its precedence graph is acyclic. Recoverable, cascadeless and strict schedules avoid abort complications.
## Concurrency control
- **Two-phase locking (2PL):** growing then shrinking phase; strict 2PL holds exclusive locks until commit and avoids cascading aborts.
- **Deadlock:** prevention with wait-die or wound-wait, or detection with a waits-for graph.
- **Timestamp ordering** and **optimistic** (validation-phase) control.
- **Multiversion schemes (MVCC)** and snapshot isolation.
Isolation levels (READ UNCOMMITTED to SERIALIZABLE) trade off against anomalies: dirty read, non-repeatable read, phantom.
## Recovery
Log-based recovery uses undo/redo with checkpoints; ARIES performs analysis, redo and undo using log sequence numbers and compensation log records. Shadow paging is an alternative.
## Locking granularity and phantom protection
Locks can be taken at row, page, table or database level; intention locks (IS, IX) signal intent so coarser locks are checked cheaply, and lock escalation trades concurrency for fewer lock entries. Strict 2PL alone does not prevent phantoms - a newly inserted row can match a range predicate that was already read - so systems use predicate locking, next-key (index gap) locking, or snapshot isolation with write-conflict detection.

## Quick self-check
1. Why can BCNF lose dependency preservation? - A dependency may span two resulting tables and can no longer be checked locally.
2. What does a cycle in the precedence graph mean? - The schedule is not conflict serializable.
3. How does strict 2PL prevent cascading rollback? - Exclusive locks are held until commit or abort, so no transaction reads uncommitted data.
