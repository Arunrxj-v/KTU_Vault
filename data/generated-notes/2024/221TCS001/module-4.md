# Advanced Database Management (221TCS001) - Module 4
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
Databases beyond a single node: distribution, NoSQL systems, analytics platforms and operational concerns.
## Distributed DBMS
Data may be fragmented (horizontal or vertical) and replicated. Distributed queries use techniques such as semi-joins; distributed transactions use two-phase commit (2PC) or 3PC. The CAP theorem says that under a network partition a system can keep at most two of consistency, availability and partition tolerance; PACELC extends it to latency versus consistency when there is no partition. ACID versus BASE captures the design trade-off.
## NoSQL families
Key-value (Redis), document (MongoDB), wide-column (Cassandra, HBase) and graph (Neo4j). Motivations are horizontal scalability, flexible schema and high availability. Costs are weaker consistency and limited query power; eventual consistency is often managed with quorum reads and writes where R + W > N gives overlap.
**Exam tip:** Classify a system under CAP: a CP store refuses some requests during a partition to stay consistent (bank ledger, HBase), while an AP store keeps answering with possibly stale data (social feed, Cassandra).
## Analytics and data warehousing
OLTP versus OLAP workloads; star and snowflake schemas with fact and dimension tables; ETL/ELT; data warehouse, data lake and lakehouse; columnar storage and compression; materialized views. OLAP operations include roll-up, drill-down, slice, dice and pivot. Big-data processing uses MapReduce and Spark.
## Trends and security
NewSQL (Spanner, CockroachDB), HTAP systems, cloud-native and serverless databases, vector databases for embeddings, and stream processing (Kafka).
Security covers authentication, authorization with GRANT/REVOKE and roles, views for row-level control, encryption at rest and in transit, prevention of SQL injection with parameterized queries, auditing, and backup with point-in-time recovery.
## Two-phase commit in detail
In 2PC a coordinator asks every participant to prepare: each does the work, writes an undo/redo log entry, and votes yes or no while still holding locks. If all vote yes, the coordinator logs commit and tells everyone to commit; otherwise it aborts. The protocol is blocking - if the coordinator fails after some participants commit, the rest must wait for recovery - which motivates 3PC and consensus-based replication.

## Quick self-check
1. State CAP with an example. - During a partition a system must choose consistency or availability; a bank ledger chooses consistency and rejects some requests, a social feed chooses availability and may return stale data.
2. What is a star schema? - A central fact table surrounded by denormalized dimension tables, optimized for OLAP.
3. Why does R + W > N give strong consistency in quorums? - Every read quorum intersects every write quorum, so a read reaches at least one copy of the latest write.
