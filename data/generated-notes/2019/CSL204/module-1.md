# Operating Systems Lab (CSL204) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This unit covers the tooling every later experiment depends on: observing processes with standard Linux utilities, reading kernel-exposed state through `/proc`, and measuring where a process spends its time. The emphasis is on interpreting output rather than memorizing flags.

## Process and binary inspection tools
- **ps** - snapshot of processes (`ps -ef`, `ps aux`); columns include PID, PPID, state, CPU and memory. State codes: `R` running/runnable, `S` interruptible sleep, `D` uninterruptible sleep, `T` stopped, `Z` zombie.
- **top** - live view of CPU, memory and per-process usage; press `k` to signal, `q` to quit.
- **strace** - traces system calls and signals made by a process (`strace -c ./prog` summarizes counts and time per call). Useful to see `fork`, `execve`, `read`, `write`, `wait4`.
- **gdb** - the GNU debugger; can start a program, set breakpoints, inspect variables and follow a child across `fork` (`set follow-fork-mode child`).
- **strings** - prints printable strings embedded in a binary; handy for spotting messages and library names.
- **objdump** - disassembles and dumps object files (`objdump -d`); `nm` lists symbols (functions and globals) from the symbol table.
- **file** - identifies a file's type (ELF executable, shared object, script, architecture).
- **od** and **xxd** - hex/octal dumps of binary data; `xxd` is the friendlier hex view, `od -c` shows characters.
- **time** - reports real, user and system time for a command; `time ./prog` is the quickest way to separate CPU time from wall-clock time.
- **fuser** - shows which process uses a file or socket (`fuser -v file`); can also signal them.

**Exam tip:** know the difference between user time (your code) and system time (kernel work on your behalf) - the `/proc` experiment asks exactly this.

## Using the /proc file system
`/proc` is a pseudo file system exposing kernel and process state as text.

- `cat /proc/cpuinfo` - processor model, cores, MHz; count `processor` lines for the number of logical CPUs.
- `cat /proc/meminfo` - `MemTotal`, `MemFree`, `MemAvailable`, buffers and cache.
- `ls /proc | grep -E '^[0-9]+$' | wc -l` - number of currently existing process directories.
- `/proc/stat` - aggregate counters: `cpu` lines, `processes` (total forks since boot), `procs_running`, `procs_blocked`, `ctxt` (context switches since boot).
- `/proc/<pid>/status` - per-process `State`, `VmRSS`, `Threads`, `voluntary_ctxt_switches`, `nonvoluntary_ctxt_switches`.
- `/proc/<pid>/stat` - fields include `utime` (14) and `stime` (15) in clock ticks, and `cutime`/`cstime` for waited-for children.

**Comparing fork counts:** `processes` in `/proc/stat` is cumulative since boot, while the count of PID directories is the number alive now. Their difference is roughly the number of processes that have already exited; the two values are not directly comparable because one is a total and the other a snapshot.

## Measuring a program's CPU time
Write a small program that prints the system time (e.g. `time(NULL)` or `date` in a shell), run it under `time`, then inspect `/proc/<pid>/stat` before it exits (or read `getrusage` in code). User time is the interval 14 field converted from clock ticks (`sysconf(_SC_CLK_TCK)`, usually 100), system time field 15. The difference between real time and user + system time is time spent waiting (I/O, scheduling).

## Quick self-check
1. Which `/proc/stat` field counts processes created since boot? `processes`.
2. What do `utime` and `stime` in `/proc/<pid>/stat` represent? CPU time in user mode and kernel mode, in clock ticks.
3. What does `objdump -d` do? Disassembles a binary into machine instructions with mnemonics.
