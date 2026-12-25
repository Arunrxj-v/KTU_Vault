# Operating Systems Lab (CSL204) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This unit uses threads for shared-memory parallelism and then simulates the classic CPU schedulers. The thread experiment shows why global result variables need joining, while the scheduling experiment turns arrival times, burst times and priorities into average waiting times for comparison.

## Multithreaded statistics (mean, median, standard deviation)
The parent reads integers from the command line into a shared array, then creates three worker threads with `pthread_create`. Each worker computes one statistic into a global variable; the parent `pthread_join`s all three before printing, otherwise it could read partially written results.

- **Mean:** μ = (Σ x_i) / n.
- **Median:** sort the values; the middle element for odd n, the average of the two middle elements for even n.
- **Standard deviation:** σ = √(Σ(x_i − μ)² / n) (population) or / (n − 1) (sample).

Compile with `-pthread`. Workers share the array read-only, so no mutex is needed for the array; the join provides the happens-before edge for the globals.

**Exam tip:** be ready to explain why `pthread_join` is required and what would happen without it.

## CPU scheduling simulation
Input a set of processes with arrival time, burst time and priority. For each algorithm, simulate over time and compute waiting time = completion − arrival − burst, then average.

- **FCFS:** run in arrival order, non-preemptive. Simple, but convoy effect - a long job delays short ones.
- **SRTF (Shortest Remaining Time First):** preemptive shortest-job-first; always run the process with the least remaining burst. Optimal for average waiting time but can starve long jobs.
- **Non-preemptive priority:** at each completion, pick the highest priority ready process (larger number = higher priority here). Low-priority jobs may starve; aging fixes that.
- **RR with quantum 3:** run ready processes in arrival order for at most 3 units each, cycling; good response time, higher context-switch overhead.

Tiny example: P1 (arrival 0, burst 7), P2 (arrival 2, burst 4). FCFS: P2 waits 5, average wait 2.5. SRTF: P2 runs at 2, P1 finishes later; P2 waits 0, P1 waits 4, average 2.

Implementation hints: keep a clock, a ready queue sorted by the algorithm's criterion, and a Gantt chart of intervals; handle idle time when no process has arrived.

## Comparing results
Tabulate average waiting time per algorithm and identify the minimum. SRTF usually wins on average waiting time; RR wins on response time and fairness; FCFS is simplest but suffers the convoy effect; priority scheduling reflects importance at the risk of starvation.

## Quick self-check
1. Why must the parent join worker threads before printing? To ensure the global statistics are fully written.
2. Which algorithm gives minimum average waiting time in general? SRTF (preemptive SJF).
3. How is waiting time computed from a Gantt chart? Waiting = completion time − arrival time − burst time.
