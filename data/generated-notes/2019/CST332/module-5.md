# Foundations Of Security In Computing (CST332) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers security at the platform and data layers: securing the operating system and its design, and the security requirements of databases - reliability, integrity and the problem of disclosure.

## Security in the Operating System
The OS is the mediator between programs and hardware, so its security determines the security of everything above it. Core mechanisms:
- **Authentication** - password hashing with salt, tokens, multi-factor; verifying identity at login.
- **Authorization and access control** - discretionary access control (ACLs, Unix rwx permissions), mandatory access control (SELinux labels), role-based access control (RBAC).
- **Memory protection** - per-process address spaces, ASLR, non-executable stacks, W^X.
- **Isolation and least privilege** - user accounts, sandboxing, capabilities, sudo.
- **Auditing/logging** and patching.
A classic failure is privilege escalation: a flaw lets a low-privilege user gain root.

## Security in the Design of Operating Systems
Security should be a design property, not an add-on. Principles:
- Reference monitor: a small, always-invoked, tamper-proof component that mediates every access (basis of the kernel's security checks).
- Protection rings / kernel vs user mode (x86 privilege levels).
- The trusted computing base (TCB) should be small enough to be verified.
- Formal models such as Bell-LaPadula (confidentiality - no read up, no write down) and Biba (integrity - no read down, no write up).
- Microkernel designs minimise the trusted code; monolithic kernels trade that for performance.
**Exam tip:** Know why a small TCB is desirable and be able to state the Bell-LaPadula rules.

## Database Security: Requirements
A database must satisfy:
- **Access control** to tables, rows, columns and views.
- **Authentication** of users and **auditing** of their actions.
- **Confidentiality** of stored data (encryption at rest).
- **Availability** (backups, replication, recovery).
- **Separation of duties** between administrators and users.
Threats include SQL injection, privilege abuse and insider misuse.

## Reliability and Integrity
- **Reliability** - the database consistently returns correct results and survives failures: ACID transactions (Atomicity, Consistency, Isolation, Durability), logging, checkpointing and recovery.
- **Integrity** - data is accurate and consistent: domain constraints, entity integrity (primary keys not null), referential integrity (foreign keys), and semantic checks.
Concurrency control (locks, timestamp ordering, MVCC) prevents anomalies from interleaved transactions.

## Database Disclosure
Disclosure is the release of sensitive data to unauthorised parties, even without breaking access controls:
- **Inference attacks** - deducing secret data from aggregate statistical results (e.g. sum/mean queries combined across overlapping sets).
- **Aggregation** - combining individually harmless items into sensitive information.
- **Direct exposure** - poorly protected columns, backups or logs.
Countermeasures: minimal privileges, views, query restriction (minimum group size, query auditing, suppression), noise injection, encryption and masking, and careful handling of backups.

## Quick self-check
1. What is a reference monitor? - A tamper-proof, always-invoked component that mediates every access request.
2. State the Bell-LaPadula rules. - No read up (simple security), no write down (star property).
3. How can inference attacks be limited? - By restricting aggregate queries (group size thresholds), auditing, suppression or adding noise.
