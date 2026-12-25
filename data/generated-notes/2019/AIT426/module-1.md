# Mining Of Massive Datasets (AIT426) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module introduces data mining on very large datasets and the distributed computing model that makes it practical. It covers the MapReduce programming model, distributed storage, and the special challenges of processing data streams that arrive continuously.

## Data mining and its goals

Data mining is the process of discovering useful, non-obvious patterns in large collections of data. It draws on statistics, machine learning, databases and algorithms.

- Common tasks include clustering, classification, association-rule mining, similarity search and link analysis.
- On massive datasets the bottleneck is usually input/output and communication, not CPU speed, so algorithms must minimise passes over the data.
- The field is often described by the "3 Vs": volume, variety and velocity.

**Exam tip:** Be ready to explain why big-data algorithms are designed to be linear or near-linear and to stream through data in few passes.

## The MapReduce paradigm

MapReduce is a programming model for parallel computation over large datasets, popularised by Google and implemented by Hadoop.

Algorithm outline:

1. Map: each input key-value pair `(k, v)` is transformed into zero or more intermediate pairs `(k', v')`.
2. Group: all intermediate values sharing the same key are collected.
3. Reduce: a reducer processes `(k', [v1, v2, ...])` and emits final output.

- The runtime handles partitioning, scheduling, retries and failure recovery.
- A combiner is an optional mini-reducer that cuts network traffic.

**Exam tip:** The word-count example (map each word to `(word, 1)`; reduce sums counts) is the standard illustration.

## Distributed storage with HDFS

The Hadoop Distributed File System stores very large files across a cluster.

- Files are split into blocks (typically 64-128 MB), and each block is replicated (commonly three copies) for fault tolerance.
- A NameNode tracks metadata while DataNodes store the actual blocks.
- The design favours streaming reads and sequential scans over random access.

**Exam tip:** Know how replication enables recovery when a DataNode fails.

## Mining data streams

A data stream is an unbounded, rapidly arriving sequence of items that cannot be stored in full.

- Algorithms keep compact summaries: counters, hash sketches, samples or windows.
- Reservoir sampling keeps a fixed-size uniform sample of the stream.
- Sliding windows keep only the most recent N items, while decayed windows weight recent items more.

**Exam tip:** Stream algorithms trade exactness for bounded memory; approximate answers with error guarantees are expected.

## Quick self-check

1. What does the reducer receive? One key and the list of all values emitted for that key by mappers.
2. Why replicate HDFS blocks? To survive DataNode failures and sustain parallel reads.
3. Give one reason stream algorithms cannot simply store all data. The stream is unbounded and memory is finite.
