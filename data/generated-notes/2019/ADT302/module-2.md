# Concepts In Big Data Analytics (ADT302) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the Hadoop ecosystem: HDFS storage, MapReduce computation, YARN resource management, and the anatomy of HDFS file reads and writes. It also connects big data requirements to the Hadoop design.

## Core components of Hadoop
Hadoop has four core modules: HDFS for distributed storage, YARN for resource management, MapReduce for batch processing, and Hadoop Common for shared libraries and utilities. Around them sit ecosystem tools such as Hive, Pig, HBase, Sqoop, Flume and Spark. A cluster typically has one NameNode (metadata), several DataNodes (blocks) and ResourceManager/NodeManager processes.
**Past KTU question:** Which are the core components of Hadoop? Explain in detail.

## HDFS and its file types
HDFS is a distributed file system: the NameNode holds metadata and block locations, DataNodes store blocks (default 128 MB) with replication (default 3). It can store text files (CSV, TSV, JSON, XML, logs), serialised formats (SequenceFile, Avro), columnar formats (ORC, Parquet), binary files (images, audio, archives) and compressed variants (gzip, bzip2, Snappy). Row formats such as SequenceFile store key-value records; columnar formats improve analytical query performance.
**Past KTU question:** Compare the specific file types of HDFS.

## Anatomy of file read and write
Read: the client asks the NameNode for block locations → the NameNode returns DataNodes sorted by network proximity → the client reads blocks directly from the nearest DataNode → on failure it retries another replica.
Write: the client requests file creation → the NameNode checks permissions and creates the metadata entry → the client writes packets through a pipeline of DataNodes → acknowledgements flow back along the pipeline → each block is replicated → the client closes the stream → the NameNode commits the metadata.
**Past KTU question:** Write about the anatomy of file read and write operation in HDFS.

## Basic Hadoop file system commands
`hdfs dfs -ls /`, `-mkdir /data`, `-put local.txt /data`, `-get /data/local.txt`, `-cat /data/local.txt`, `-cp`, `-mv`, `-rm`, `-rm -r`, `-du -h`, `-df -h`, `-chmod` and `-tail` cover listing, upload, download, copy, move, delete, space usage and permissions.
**Past KTU question:** List the different Hadoop commands for basic file system operations.

## MapReduce programming model
The map function turns (k1, v1) into a list of (k2, v2); the shuffle/sort groups values by key; the reduce function turns (k2, list(v2)) into output (k3, v3). In the road enrichment example, GPS point records and road map records are tagged by road segment id in the mapper; the reducer joins road attributes onto each point. Word count is the other classic illustration.
**Past KTU question:** Describe the Map Reduce job implementation in the case of Road Enrichment example.

## YARN and its schedulers
YARN has a ResourceManager (global), NodeManagers (per node), an ApplicationMaster (per application) and containers (allocated resources). Schedulers: FIFO - one queue, simple, but head-of-line blocking; Capacity - queues with guaranteed capacity, elastic borrowing, good for multi-tenant clusters; Fair - equal shares by weight, good for mixed interactive and batch workloads.
**Past KTU question:** Explain the types of Schedulers available in YARN.

## How big data and Hadoop relate
Big data describes the volume, variety and velocity problem; Hadoop provides the scalable, fault-tolerant and relatively cheap storage plus processing platform that solves it. Hadoop is therefore the enabling infrastructure for many big data analytics pipelines.
**Past KTU question:** How are big data and Hadoop related to each other?

## Quick self-check
1. What is the role of the NameNode? - It stores metadata and block locations; DataNodes hold the actual blocks.
2. Which scheduler gives each queue a guaranteed share? - The Capacity Scheduler.
3. In MapReduce, where does sorting happen? - In the shuffle phase between map and reduce.
