# Operating Systems Lab (CSL204) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Inter-process communication (IPC) lets separate processes exchange data despite having distinct address spaces. This unit implements the three classic mechanisms on Linux - pipes, System V message queues and shared memory - using the same pattern: create the channel, exchange data, then destroy it.

## Pipes
A pipe is an unidirectional byte stream with two file descriptors: `fd[0]` for reading, `fd[1]` for writing. It is created by `pipe(fd)` (or the shell's `|`) and is inherited by children across `fork`.

For the expression-evaluation experiment, one process computes an inner term and writes the result to the pipe; the other reads it, computes the outer term, and prints the answer. Sketch:

```c
int fd[2]; pipe(fd);
if (fork() == 0) {           /* child: inner part, e.g. a + b */
    close(fd[0]);
    int r = a + b;
    write(fd[1], &r, sizeof r);
    _exit(0);
}
close(fd[1]);               /* parent: outer part, e.g. r * c */
int r; read(fd[0], &r, sizeof r);
printf("%d\n", r * c);
wait(NULL);
```

Rules to remember: close unused ends (else the reader may block forever), read/write are blocking by default, and numeric data should be written as fixed-size values, not text.

**Exam tip:** a pipe carries no message boundaries - the reader must know how much to expect or use a framing convention.

## Message queues
A System V message queue is a kernel-maintained linked list of typed messages, accessible by an identifier: `msgget(key, IPC_CREAT | 0666)`, `msgsnd(id, &msg, len, 0)`, `msgrcv(id, &msg, len, type, 0)`, `msgctl(id, IPC_RMID, NULL)`.

In the palindrome experiment, process 1 sends a string; process 2 receives it, reverses it, and sends it back with a different message type; process 1 compares the original with the reversed string and prints palindrome or not. Messages are discrete, so boundaries are preserved, and the type field lets both directions share one queue.

## Shared memory
Shared memory maps one physical region into several address spaces: `shmget(key, size, IPC_CREAT | 0666)`, `shmat(id, NULL, 0)`, then ordinary pointer access, and `shmdt(addr)` plus `shmctl(id, IPC_RMID, NULL)` to clean up.

Because access is direct, shared memory is the fastest IPC but provides **no synchronization** - semaphores or a pipe-based handshake are needed to avoid races. In the experiment, process 1 writes three strings into the segment; process 2 reads them, concatenates with spaces, and writes the result back; process 1 prints it with flipped case (upper ↔ lower), e.g. `Hello S4 Students` → `hELLO s4 sTUDENTS`. A simple handshake uses a flag in the segment or a pair of pipes to signal "data ready" and "result ready".

## Quick self-check
1. Which IPC mechanism is fastest and why? Shared memory - data is not copied through the kernel.
2. What synchronization problem does shared memory have? Concurrent access races; it needs semaphores or flags.
3. How does a message queue preserve message boundaries? Each `msgsnd`/`msgrcv` transfers one typed message.
