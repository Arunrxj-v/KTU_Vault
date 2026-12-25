# Malware Forensics (CCT352) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers dynamic analysis: observing malware while it runs, monitoring the artifacts it leaves, recognising and defeating anti-analysis tricks, and using sandboxes, monitors, sniffers and debuggers. It closes with signature-based and non-signature detection.

## Live and Dead Malware Analysis
- **Live analysis** runs the sample on an instrumented system and observes behaviour in real time (processes, files, registry, network).
- **Dead analysis** examines artifacts after execution, such as a memory image, disk image or captured logs, without the running sample.
- Traces to collect: process and thread creation, file writes, registry modifications, network connections and API calls.
- Both need isolation, snapshots, logging and a documented baseline.

**Exam tip:** Live analysis sees behaviour; dead analysis reconstructs it from artifacts.

## Monitoring System Calls, API Calls, Registries and Network Activity
- User-mode programs call the Windows API, which reaches the native API and then kernel system calls; Linux programs call the kernel directly through the system-call interface.
- Tools: Process Monitor (process, file, registry and network events), `strace` on Linux, Regshot for registry snapshots, and Wireshark for traffic.
- Network indicators include contacted IP addresses and domains, HTTP requests, DNS queries and beaconing intervals.
- Registry keys reveal persistence (Run keys, services, COM hijacking).

**Exam tip:** Correlate a process event with the file, registry and network events that follow it.

## Anti-Dynamic Analysis Techniques
Malware tries to detect or frustrate the analysis environment.
- **Anti-VM:** checks hardware and firmware strings, MAC address prefixes, registry keys, installed drivers, CPU features, disk size or timing anomalies.
- **Runtime evasion:** delays and sleeps, checking for user interaction, unpacking only at runtime, process injection, and self-deletion.
- Anti-debugging: `IsDebuggerPresent`, timing checks, exception tricks and checking for breakpoints.
- Countermeasures: hardened and realistic VM images, fake user activity, patching checks, hiding the debugger, and using a physical analysis machine.

**Exam tip:** A sample that behaves benignly in a sandbox may simply have detected it.

## Malware Sandbox and Monitoring Tools
- A **sandbox** is an isolated, automated environment that runs the sample and reports behaviour; Cuckoo is a classic open-source example. Its limitations are detection by the sample and short observation windows.
- **Process Monitor** shows real-time events with filters by process, operation, path and result; boot logging captures early activity.
- **Wireshark** captures packets; display filters, statistics and "follow TCP stream" help reconstruct command-and-control traffic.
- **Kernel vs user mode:** user-mode code runs with restricted privileges, while kernel-mode drivers have full access; rootkits exploit this to hide.
- **OllyDbg** is a user-mode debugger with a disassembly view, registers, memory dump and stack.

**Exam tip:** Save a Process Monitor capture as a CSV or PML file for later timeline analysis.

## Debugging – Breakpoints, Tracing, Exception Handling and Patching
- **Breakpoints:** software (INT3), hardware (debug registers) and memory breakpoints on access or execution.
- **Tracing:** single-step (step into), step over and run to cursor, plus conditional logging of registers and memory.
- **Exception handling:** debuggers catch first- and second-chance exceptions, which may be anti-debugging tricks.
- **Patching:** modify bytes or branch instructions to bypass checks or restore functionality; record the original bytes.
- Always combine debugging with notes on addresses, modules and the image base (ASLR complicates addresses).

**Exam tip:** Distinguish breakpoints by mechanism and by what they can detect.

## Malware Detection Techniques
- **Signature-based:** match known byte patterns or hashes. Variants include signatures for packed malware (matching the unpacker stub), metamorphic signatures (matching normalised code) and polymorphic signatures (matching decrypted variants or emulated behaviour).
- Strengths: fast and few false positives for known families. Weaknesses: blind to new or modified samples.
- **Non-signature based:** similarity-based techniques (fuzzy hashing, code similarity, function matching) and machine-learning methods (features from strings, imports, APIs, n-grams; classifiers such as decision trees or neural networks).
- Strengths: can generalise to unseen variants. Weaknesses: false positives and the need for good training data.
- Heuristic and behaviour-based detection sits between the two.

**Exam tip:** Explain why polymorphism defeats simple signatures and why machine learning can generalise.

## Quick self-check
1. What is the difference between live and dead analysis? — Live observes a running sample; dead examines artifacts after execution.
2. Which tool captures network packets? — Wireshark.
3. Why can metamorphic malware evade signatures? — It rewrites its own code structure while keeping the same behaviour.
