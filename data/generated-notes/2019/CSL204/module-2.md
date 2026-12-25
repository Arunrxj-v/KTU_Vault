# Operating Systems Lab (CSL204) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This unit is the standard process-creation trio: `fork` to duplicate, `exec` to replace, and `wait` to synchronize with a child. The experiments also introduce process trees and the parent-child PID relationship, which underpin the later multithreading, IPC and scheduling work.

## fork: creating a process
`pid_t fork(void)` creates a child that is nearly an exact copy of the parent (address space copied lazily, file descriptors shared). It returns:

- the child's PID in the parent,
- `0` in the child,
- `-1` on failure.

```c
#include <stdio.h>
#include <unistd.h>
int main(void) {
    pid_t p = fork();
    if (p == 0) printf("child: pid=%d ppid=%d\n", getpid(), getppid());
    else if (p > 0) printf("parent: pid=%d child=%d\n", getpid(), p);
    return 0;
}
```

The parent's PID is the child's PPID. Both processes run concurrently after the call, and their output order is not fixed - a common viva question.

## Executing a program: execvp
The `exec` family replaces the current process image with a new program; on success it never returns. `execvp(file, argv)` searches `PATH` when `file` has no slash and takes a NULL-terminated argument vector including `argv[0]`.

```c
char *args[] = {"myadder", "3", "4", NULL};
execvp("myadder", args);
perror("execvp");   /* only reached on failure */
```

`myadder` reads `argv[1]` and `argv[2]`, converts them with `atoi`, and prints the sum. A common mistake is forgetting that `argv[0]` conventionally repeats the program name, and that `exec` does not preserve the old code.

## wait and process synchronization
`wait(&status)` (and `waitpid(pid, &status, 0)`) blocks until a child terminates, then reaps it and returns its PID. Use `WIFEXITED`, `WEXITSTATUS`, `WIFSIGNALED` and `WTERMSIG` to decode `status`.

Without `wait`, a terminated child becomes a **zombie** (state `Z`) until the parent reaps it; if the parent dies first the child is reparented and eventually reaped by init/systemd. In the classic experiment, the child prints `PCCSL407` and the parent prints `Operating Systems Lab`; calling `wait` before the parent's print guarantees the order `PCCSL407 Operating Systems Lab`.

**Exam tip:** explain why the required order needs `wait` - the scheduler may otherwise run either process first.

## Observing the process tree
`pstree -p <pid>` prints the ancestry of a process as a tree with PIDs; `ps -o pid,ppid,stat,cmd` shows the same relationship in a table. Starting from the child and walking up via `getppid()` demonstrates that every process descends from the init/systemd root. `sleep` between forks makes the tree easier to observe.

## Quick self-check
1. What does `fork` return in the child? Zero.
2. Why does `execvp` not return on success? The process image is replaced by the new program.
3. What happens to an unreaped terminated child? It stays a zombie until the parent calls `wait`.
