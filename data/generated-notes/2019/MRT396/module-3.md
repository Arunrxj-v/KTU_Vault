# Advanced Computer Concept For Automation (MRT396) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module surveys operating systems, computer networks and databases as the systems software layer of automation. It covers processes and scheduling, memory management, the TCP/IP model, fieldbus networking and relational data handling.

## Operating systems
An OS manages hardware and provides services to applications.

Key functions:
- **Process management:** creation, scheduling, synchronization and inter-process communication.
- **Memory management:** virtual memory, paging and protection.
- **File systems:** persistent storage abstraction.
- **Device drivers and I/O management.**

Scheduling policies: first-come first-served, shortest job first, round robin, priority scheduling and rate-monotonic scheduling for periodic real-time tasks.

Key points:
- General-purpose OSes optimize throughput; real-time OSes guarantee bounded latency.
- A deadline miss in a control loop can be a system failure, so priority inversion must be handled (e.g., priority inheritance).
- Semaphores and mutexes protect shared data; deadlock requires mutual exclusion, hold-and-wait, no preemption and circular wait to be prevented or detected.

**Exam tip:** define the four necessary conditions for deadlock.

## Computer networks
The TCP/IP model has four layers: application, transport, internet and link (the OSI reference model has seven).

- **IP:** connectionless addressing and routing (IPv4/IPv6).
- **TCP:** reliable, ordered byte stream with flow and congestion control.
- **UDP:** connectionless datagrams, lower latency, used for cyclic real-time data where fresh data matters more than delivery.
- **Ethernet:** dominant link layer; switches forward frames by MAC address.

Key points:
- Subnets, routing tables and gateways determine reachability.
- Latency, jitter and bandwidth are the key performance parameters for automation.
- Network segmentation separates control, safety and enterprise traffic.

## Industrial networks
- **Fieldbus (Profibus, CANopen):** deterministic, low bandwidth, many devices.
- **Industrial Ethernet (Profinet, EtherCAT, EtherNet/IP):** high bandwidth, integration with IT, real-time variants.
- **Modbus:** simple master/slave protocol widely used for meters and drives.
- **OPC UA:** platform-independent, secure data exchange with information modelling.

Key points:
- Determinism (bounded worst-case latency) is more important than raw speed for control.
- Gateways bridge field level and supervisory level.
- Time synchronization (e.g., PTP) is needed for coordinated actions and event logs.

## Databases
Relational databases organize data into tables (relations) with rows and columns, constrained by keys.

- **SQL:** DDL (create/alter), DML (select/insert/update/delete), DCL (grant).
- **Normalization:** 1NF (atomic values), 2NF (no partial dependencies), 3NF (no transitive dependencies) reduce redundancy.
- **Transactions:** ACID properties - Atomicity, Consistency, Isolation, Durability.
- **Indexes:** speed up lookups at the cost of storage and write time.

Key points:
- Time-series historians are specialized databases for process data with timestamped values.
- NoSQL stores trade strict schemas for scale and flexibility.
- Concurrent access from many automation clients requires isolation levels and locking.

**Exam tip:** state ACID with one sentence each and give an example of a lost-update problem.

## Cloud and edge computing
Edge devices process data locally to meet latency needs and reduce bandwidth; cloud platforms provide storage, analytics and remote dashboards.

Key points:
- Edge computing keeps control loops local and deterministic.
- Cloud services suit long-term analytics, fleet management and ML training.
- Security and data ownership must be decided at the architecture level.

## Quick self-check
1. Name the four TCP/IP layers. Answer: application, transport, internet, link.
2. What does ACID stand for? Answer: Atomicity, Consistency, Isolation, Durability.
3. Why do control networks favor determinism? Answer: bounded worst-case latency keeps control loops stable.
