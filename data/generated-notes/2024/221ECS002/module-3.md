# Cloud Computing (221ECS002) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers cloud storage and data management: the storage types offered, how they achieve durability and consistency, and the database services - relational and NoSQL - that applications use.

## Storage types
- **Object storage** (S3-style): flat namespace of buckets and objects with metadata; HTTP API; virtually unlimited scale; ideal for backups, media, static sites. Strong read-after-write consistency in modern services.
- **Block storage**: virtual disks attached to VMs (EBS-style); low latency; used for databases and file systems.
- **File storage**: shared NFS/SMB file systems for many clients.
- **Archive/tiering**: cold storage at lower cost with retrieval delay (Glacier-style).
- Key properties: durability (e.g. 11 nines), availability, and cost per GB-month plus request charges.

**Exam tip:** Match workloads to storage - object for media/backups, block for databases, file for shared documents.

## Distributed storage internals
- Data is chunked and replicated (or erasure-coded) across nodes and racks.
- **Consistency models:** strong, eventual, causal, read-your-writes.
- The CAP theorem: under a network partition a system must choose consistency or availability; PACELC extends it with latency trade-offs when there is no partition.
- Consensus protocols (Paxos/Raft) coordinate metadata and leader election.

## Database services
- **Relational (RDS, Cloud SQL):** ACID transactions, SQL, schema; scaling is vertical plus read replicas.
- **NoSQL families:** key-value (DynamoDB), document (MongoDB/Firestore), column (Cassandra/BigQuery), graph (Neo4j).
- **Data warehousing:** columnar analytical stores (BigQuery, Redshift) separate compute from storage.
- Data lake and lakehouse patterns combine raw storage with schema-on-read and governance.
- Caching layers (Redis, CDN) and message queues (Kafka, SQS) complete the data architecture by absorbing burst load and decoupling producers from consumers.

**Exam tip:** Justify a database choice by workload - OLTP vs analytics, consistency needs, scale pattern.

## Data lifecycle and governance
- Ingestion, processing (ETL/ELT), storage tiers, archiving and deletion.
- Backup, replication across regions and disaster recovery with RPO/RTO targets.
- Governance: classification, access control, encryption at rest and in transit, retention and sovereignty.

## Quick self-check
1. Which storage type suits a VM's database volume? - Block storage.
2. State the CAP theorem in one line. - During a network partition, a distributed system can guarantee consistency or availability, not both.
3. What do RPO and RTO mean? - Maximum acceptable data loss and maximum acceptable recovery time.
