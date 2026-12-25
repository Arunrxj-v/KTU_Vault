# Malware Forensics (CCT352) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces malware, its evolution and categories, and the two basic analysis approaches, static and dynamic. It then examines analysis techniques, the supporting tools, and static analysis in detail.

## Introduction to Malware and Malware Threats
Malware is software intentionally designed to disrupt a system, damage data, gain unauthorised access or gather information.
- It attacks confidentiality (theft, spyware), integrity (tampering, ransomware) and availability (denial of service, wipers).
- Modern threats are often financially motivated, organised and distributed through phishing, exploits, malicious downloads and supply-chain compromise.
- Botnets, ransomware and espionage toolkits amplify the impact through scale and remote control.
- Threats are assessed by capability, intent and opportunity.

**Exam tip:** Malware is defined by its malicious intent, not by whether it is a virus.

## Evolution of Malware and Malware Types
Malware evolved from early experimental viruses and worms to organised criminal and state-linked operations, with modular, evasive and rapidly updated families.
- **Virus:** code that attaches to a host file or boot sector and needs a host to replicate.
- **Worm:** self-replicating across networks without a host program.
- **Trojan:** disguised as legitimate software.
- **Backdoor/RAT:** provides remote access.
- **Rootkit:** hides itself with privileged access.
- **Spyware/keylogger:** collects data or keystrokes.
- **Ransomware:** encrypts data and demands payment.
- **Bot:** joins the host to a remote-controlled network.
- **Dropper/loader:** installs the actual payload.
- **Logic bomb:** triggers malicious code on a condition.

**Exam tip:** Distinguish virus (needs a host) from worm (self-propagating).

## Types of Malware Analysis
- **Static analysis** examines the file without executing it: hashes, strings, file type, PE headers, imports, disassembly.
- **Dynamic analysis** executes the sample in a controlled environment and observes its behaviour: processes, file and registry changes, network traffic.
- Static analysis is safer and faster but is defeated by packing and obfuscation.
- Dynamic analysis reveals actual behaviour but risks infection and may be fooled by sandbox detection.
- The two are complementary: static analysis guides the dynamic run and dynamic findings feed further static digging.

**Exam tip:** State the goal, the environment required and the main limitation for each type.

## Malware Analysis Techniques – Obfuscated and Deobfuscated Analysis
Obfuscation hides the meaning of code; deobfuscation recovers it.
- Packing compresses or encrypts the payload, which is unpacked at runtime.
- Other techniques include encoded strings (base64, XOR), junk code, anti-disassembly tricks and polymorphism.
- Deobfuscation steps: identify the packer, let the sample unpack (dynamically), dump the unpacked image from memory, repair the import table, then analyse.
- String decoding may be done by hand or with scripts.

**Exam tip:** A small file with few imports and a high-entropy section usually indicates packing.

## Malware Analysis Tools
- **Static tools:** hash utilities (`md5sum`, `sha256sum`), `strings`, file type identification, PE viewers, Dependency Walker, IDA Pro or Ghidra for disassembly, and VirusTotal for reputation.
- **Dynamic tools:** sandboxes such as Cuckoo, Process Monitor and Process Explorer, Wireshark, Regshot, and debuggers such as OllyDbg or x64dbg.
- Choose tools by question: identification, behaviour, persistence, or code understanding.

**Exam tip:** Know one tool for each purpose rather than a long list.

## Static Analysis in Practice
1. Record cryptographic hashes before touching the sample.
2. Identify the file type and architecture; confirm it is an executable.
3. Extract printable strings and look for URLs, IP addresses, file names and registry keys.
4. Inspect the PE header: sections, entry point, imports and section entropy.
5. Detect packing and disassemble around the entry point.
6. Collect indicators of compromise and document every step.

**Exam tip:** Static analysis never runs the code, so hash and quarantine the sample first.

## Quick self-check
1. Which malware type self-propagates without a host program? — A worm.
2. What does packing achieve? — It hides the real code from static analysis.
3. Name one static and one dynamic tool. — `strings` (static) and Wireshark (dynamic).
