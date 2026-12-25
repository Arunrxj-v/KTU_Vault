# Operating Systems Lab (CSL204) - Module 5
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This unit applies semaphores to four classical concurrency problems: writer-priority readers-writers, banker's algorithm, deadlock detection and dining philosophers. Each program must demonstrate both correctness (no lost updates, no deadlock) and a clear output trace of the states involved.

## Readers-writers with writer priority
Readers may share the database; writers need exclusive access. Plain reader-priority can starve writers, so writer priority blocks new readers once a writer is waiting.

Typical semaphores: `mutex` (protects counters), `wrt` (database access), `readTry` (blocks new readers when a writer waits), plus counters `readcount` and `writecount`. A writer increments `writecount`, holds `readTry` on the first writer, and waits on `wrt`; a reader waits on `readTry` before entering. Output should show interleaved reader/writer sections with no overlap of a writer and anyone else.

**Exam tip:** be able to state which semaphore enforces mutual exclusion on the shared resource (`wrt`) and which prevents reader starvation of writers (`readTry`).

## Banker's algorithm
Given `Available`, `Max`, `Allocation` and `Need = Max − Allocation` for n processes and m resource types, check safety:

1. `Work = Available`, `Finish[i] = false`.
2. Find an unfinished i with `Need[i] ≤ Work`; if none, go to 4.
3. `Work += Allocation[i]`, `Finish[i] = true`; repeat 2.
4. If all `Finish` are true, the state is safe and the order found is a safe sequence.

A resource request is granted only if `Request ≤ Need`, `Request ≤ Available`, and the resulting state is still safe. Tiny example: Available = [3 3 2] with Need rows [1 2 2], [2 2 1] ... yields a safe sequence such as P0, P2, P1.

## Deadlock detection
Keep `Work = Available` and, for each process, `Request` (or `Need`). Repeatedly mark a process finished if its request can be met and its allocation is released. Processes left unmarked are deadlocked; their allocated resources can be recovered by termination or preemption. Unlike banker's, detection does not require a priori Max; it runs periodically and answers "is there a cycle now?"

## Dining philosophers
Five philosophers alternate thinking and eating, each needing two forks shared with neighbours. A naive semaphore-per-fork solution deadlocks when all pick up their left fork.

Solutions:
- **Asymmetry:** odd philosophers pick left first, even pick right first.
- **Limit concurrency:** a semaphore of size 4 permits at most four to try at once.
- **Monitor / state machine:** allow eating only if both neighbours are not eating.
- **Pick up both or none:** protect fork acquisition with a mutex.

The output should show each philosopher thinking, waiting and eating, with no two neighbours eating simultaneously.

**Exam tip:** name the four necessary deadlock conditions (mutual exclusion, hold and wait, no preemption, circular wait) and map each solution to the condition it breaks.

## Quick self-check
1. Which condition does the "limit to four philosophers" solution break? Circular wait (one cannot complete the cycle).
2. What does a safe state guarantee in banker's algorithm? At least one completion order exists, so deadlock can be avoided.
3. How do you identify deadlocked processes in detection? Those that remain unfinished after repeated resource-release rounds.
