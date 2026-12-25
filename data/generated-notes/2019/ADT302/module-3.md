# Concepts In Big Data Analytics (ADT302) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers NoSQL storage and query tools: HBase (data model, features, comparison with RDBMS), Pig (architecture, execution modes, comparison with databases) and Hive (table types and partitioning syntax).

## HBase and its features
HBase is a distributed, column-oriented NoSQL database built on HDFS and modelled on Google Bigtable. Features: schema-less design with column families, sparse storage (only present cells are stored), automatic sharding into regions, replication, high write throughput, consistent per-row reads/writes, versioned cells, key-based access, and integration with MapReduce, Pig and Hive.
**Past KTU question:** What is HBase and what are its features?

## HBase data model
A table is a sorted map of rows keyed by the row key. Rows contain column families (fixed at schema creation), which contain columns (qualifiers) created on demand. A cell is identified by {row key, family:qualifier, timestamp} and holds multiple versions. Rows are sorted lexicographically by row key and split into regions served by RegionServers, which makes the row key design the central performance decision.
**Past KTU question:** Explain HBase Data Model.

## HBase vs RDBMS
RDBMS: fixed schema, relational tables, SQL, full ACID transactions, joins, vertical scaling, best for structured OLTP. HBase: flexible schema, wide sparse map, API/Get/Scan instead of SQL, per-row atomicity, no native joins, horizontal scaling, best for huge semi-structured data with high write rates.

## Pig: architecture and execution modes
Pig is a dataflow scripting platform with Pig Latin. Its components are the Grunt shell, the parser, the logical-plan optimizer and the execution engine that compiles scripts to MapReduce (or Tez/Spark) jobs. Execution modes are Local mode (single JVM, local file system, for small data and debugging) and MapReduce mode (distributed on HDFS).

Pig vs databases: Pig is procedural, ETL-oriented, schema-on-read, read-mostly, lazily evaluated, with no indexes or transactions; a database is declarative (SQL), schema-on-write, indexed and transactional.
**Past KTU questions:** Compare Pig with Databases; Explain Pig architecture in detail. What are its components?; Explain two execution types or modes in PIG.

## Hive: tables and partitioning
Hive is a SQL-like data warehouse layer over HDFS: HiveQL is compiled to MapReduce, Tez or Spark. Table types are managed (internal) tables, whose data is deleted with the table, and external tables, which merely reference existing HDFS data. Partitioned tables split data into directories by column value; bucketed tables hash data into fixed files.

```sql
CREATE TABLE sales (id INT, name STRING, amount DOUBLE)
ROW FORMAT DELIMITED FIELDS TERMINATED BY ',';
CREATE TABLE sales_p (id INT, name STRING, amount DOUBLE)
PARTITIONED BY (region STRING);
LOAD DATA LOCAL INPATH '/tmp/s.csv' INTO TABLE sales_p PARTITION (region='South');
```
**Past KTU question:** What are the different types of Tables in Hive? Explain. Write the syntax to create a table and partition in Hive.

## Quick self-check
1. HBase is modelled after which Google system? - Bigtable.
2. Give one difference between Pig and a SQL database. - Pig is procedural, schema-on-read and non-transactional; SQL databases are declarative, schema-on-write and transactional.
3. Which Hive table drops its underlying data when dropped? - A managed (internal) table.
