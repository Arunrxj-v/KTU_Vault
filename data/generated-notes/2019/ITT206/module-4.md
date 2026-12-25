# Database Management Systems (ITT206) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces distributed data management beyond the relational model: the CAP theorem and BASE properties, NoSQL database families and their data models, how SQL-like patterns reappear in NoSQL systems, when NoSQL is appropriate, and current trends in distributed database architecture.

## CAP Theorem & BASE Properties
The **CAP theorem** states that a distributed data store can simultaneously guarantee at most two of:
- **Consistency:** every read sees the latest write (linearizability).
- **Availability:** every request receives a response.
- **Partition tolerance:** the system keeps working despite dropped messages between nodes.

Since network partitions are unavoidable, systems choose CP (refuse requests when partitioned) or AP (answer with possibly stale data). **BASE** is the AP-style alternative to ACID:
- **Basically Available** - degraded but responsive service.
- **Soft state** - state may change without input due to replication.
- **Eventual consistency** - replicas converge given time.

**Exam tip:** Explain CAP with a partition scenario - during a partition you choose consistency or availability.

## Introduction to NoSQL Databases
NoSQL ("not only SQL") databases relax fixed relational schemas to scale horizontally.
- Schema-flexible, often denormalised, designed for distribution and high write throughput.
- Categories: key-value, document, column-family and graph stores.
- Trade-offs include weaker consistency guarantees and limited joins and transactions.

## Document Stores & Key-Value Stores
- **Key-value stores** (Redis, DynamoDB): the simplest model - a key mapped to an opaque value; operations are get, put, delete. Very fast and easily partitioned; the value is opaque to the database.
- **Document stores** (MongoDB, CouchDB): values are JSON/BSON-like documents with nested structure; queries can filter on document fields and indexes; each document is a self-contained record, so related data is often embedded.

## Graph Stores & Column Family Stores
- **Graph stores** (Neo4j): nodes and edges with properties; traversal-oriented queries suit social networks, recommendations and path finding; performance follows relationships rather than joins.
- **Column-family stores** (Cassandra, HBase): rows with sparse, sorted column families, modelled on Bigtable; wide rows and tunable consistency make them suitable for time-series and very large write-heavy workloads.

## SQL Architectural Patterns in NoSQL
Relational concepts reappear in weaker forms: secondary indexes, materialised views in some engines, SQL-like query languages (CQL, N1QL), and even multi-document ACID transactions in newer versions. Denormalisation replaces joins; application-side joins replace the query optimiser's work.

## NoSQL Use Cases & Limitations
- **Good for:** large volumes of semi-structured data, high write rates, horizontal scale-out, flexible schemas, caching, session stores, content management and graph analytics.
- **Limitations:** weaker consistency, limited ad-hoc joins, less mature tooling, duplication that must be kept in sync, and schema rules enforced only in the application.

## Distributed Database Architectural Trends
- Sharding/partitioning for horizontal scale, replication for availability and read scaling.
- Leader-based vs leaderless replication; quorum reads/writes (R + W > N).
- Consensus protocols (Paxos, Raft) for strongly consistent coordination.
- NewSQL systems (Google Spanner, CockroachDB) aim for SQL and ACID at distributed scale using consensus and clock synchronisation.
- Multi-model databases and serverless/cloud-native storage-compute separation are current directions.

## Quick self-check
1. *Why can't a distributed database guarantee C, A and P together?* - During a network partition a node cannot both answer requests and be sure its answer is consistent with the other side, so it must sacrifice one.
2. *What distinguishes a document store from a key-value store?* - In a document store the value is a structured document that can be queried and indexed on its fields; in a key-value store the value is opaque.
3. *What does quorum condition R + W > N guarantee?* - Every read set overlaps every write set, so a read sees the most recent write.
