# Advanced Computer Concept For Automation (MRT396) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers software engineering, programming concepts, artificial intelligence and cybersecurity as they apply to automation. It discusses the software life cycle, structured and object-oriented programming, IEC 61131-3 control languages, industrial AI applications and the security of connected plants.

## Software engineering
The software life cycle: requirements, design, implementation, testing, deployment and maintenance.

- **Waterfall:** sequential; suitable for stable, safety-regulated projects.
- **Agile / iterative:** short increments with continuous feedback.
- **V-model:** verification and validation paired with each development phase; common in industrial control.
- **Version control and automated testing** support traceability and regression safety.

Key points:
- Requirements traceability is essential in regulated automation.
- Testing includes unit, integration, system and acceptance levels, plus factory and site acceptance tests for control systems.
- Code reviews and static analysis reduce defects early.

**Exam tip:** explain why the V-model suits safety-critical control software.

## Programming concepts
- **Structured programming:** sequence, selection, iteration; modular functions and clear control flow.
- **Object-oriented programming:** classes, objects, encapsulation, inheritance and polymorphism.
- **Scripting languages:** Python, JavaScript for tooling, HMI logic and data analysis.
- **Compiled languages:** C/C++ for firmware, Rust increasingly for safety-conscious systems.

Key points:
- Encapsulation hides device details behind interfaces.
- Reusable function blocks reduce engineering effort across machines.
- Garbage-collected languages trade latency determinism for developer productivity.

## IEC 61131-3 control languages
The standard defines five programming languages for PLCs:
- **Ladder diagram (LD):** graphical, relay-like.
- **Function block diagram (FBD):** graphical signal flow.
- **Structured text (ST):** high-level textual language.
- **Instruction list (IL):** low-level, deprecated in newer editions.
- **Sequential function chart (SFC):** state-machine structure.

Key points:
- ST is preferred for complex algorithms; LD for maintenance-friendly interlocks.
- Program organization units (POUs), tasks and configurations structure the project.
- Scan-cycle behavior matters: outputs update after the logic executes.

## Artificial intelligence in automation
- **Machine learning:** classification for defect detection, regression for soft sensors, predictive maintenance from vibration and current signatures.
- **Computer vision:** inspection, OCR, object localization.
- **Expert systems and fuzzy control:** rule-based decisions with uncertain inputs.
- **Reinforcement learning:** promising for tuning but hard to certify.

Key points:
- Training data quality and drift monitoring determine success.
- Models must meet the same safety and explainability requirements as conventional logic when they affect control.
- Edge inference keeps latency low; cloud training handles large datasets.

**Exam tip:** distinguish classification, regression and clustering with one automation example each.

## Cybersecurity for automation
Industrial control systems have long lifetimes and physical consequences, so security differs from IT security.

- **Concepts:** confidentiality, integrity, availability - with availability usually paramount in control.
- **Threats:** unauthorized access, malware, network scanning, insider misuse, insecure remote access.
- **Defenses:** network segmentation and zones/conduits (IEC 62443), least privilege, patching policy, backups, monitoring, secure remote access, device hardening, and safety functions independent of the network.

Key points:
- Never expose PLCs directly to the internet.
- Defense in depth assumes some layers will fail.
- Incident response must include safe process states.

## Quick self-check
1. Which life-cycle model pairs testing with each design phase? Answer: the V-model.
2. Name the five IEC 61131-3 languages. Answer: LD, FBD, ST, IL and SFC.
3. Which security property dominates in industrial control? Answer: availability.
