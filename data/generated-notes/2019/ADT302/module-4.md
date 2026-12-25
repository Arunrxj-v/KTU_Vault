# Concepts In Big Data Analytics (ADT302) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the stream data model, the practical issues of stream processing, approximate stream algorithms (DGIM and Flajolet-Martin) and large-scale filtering with Bloom filters.

## Stream data model
A stream is an unbounded, ordered sequence of items arriving continuously; queries are standing queries evaluated over sliding or tumbling windows. Sources include sensors, logs, clicks and transactions. Systems such as Kafka Streams, Flink and Spark Streaming implement this model, trading complete storage for bounded memory and low latency.
**Past KTU question:** How does the stream data model impact real-time data processing and analytics?

## Issues in stream processing
- Data is unbounded, so it cannot all be stored; algorithms must work in one pass.
- Out-of-order and late events; event time vs processing time; watermarks.
- Window semantics and state management.
- Delivery guarantees (at-least-once vs exactly-once) and fault tolerance via checkpointing.
- Backpressure and the throughput-latency trade-off.
- Approximate answers using sketches when exact answers are too expensive.
**Past KTU question:** Discuss the issues in stream processing.

## DGIM algorithm
DGIM counts 1s in a sliding window of a bit stream in logarithmic space with at most 50% error. It stores buckets as (timestamp of most recent 1, size = a power of 2). At most two buckets of each size exist; when a third same-size bucket appears, the two oldest merge into one double-size bucket. The estimate sums all bucket sizes except the oldest ones plus half of the oldest bucket sizes. Use cases: network traffic monitoring, click counts in a window, trending-term counts.
**Past KTU question:** Explain DGIM algorithm with its use cases.

## Flajolet-Martin algorithm
Flajolet-Martin estimates the number of distinct elements. Each element is hashed to a bit string; R is the maximum number of trailing zeros observed. The estimate is about 2^R. Example: if hashes show a maximum of three trailing zeros, the estimate is 8 distinct elements. Multiple hash functions are combined (median of groups of averages) to reduce variance. It is used for distinct users, IP addresses or queries.
**Past KTU question:** Explain Flajolet-Martin algorithm with an example.

## Filtering huge username sets
When a website checks whether a username is available, hitting a huge database for every candidate is expensive. A Bloom filter - a bit array with k hash functions - answers membership cheaply: 0 means definitely available, 1 means possibly taken, so only positives are confirmed against the database. This removes most lookups with tiny memory.
**Past KTU question:** Some websites check availability of username by searching millions of usernames registered with it. Identify one effective method to filter data as in this type of scenario.

## Quick self-check
1. What is the space cost of DGIM? - O(log N) buckets, i.e. O(log² N) bits for a window of N bits.
2. What does 2^R estimate in Flajolet-Martin? - The number of distinct elements.
3. What does a 0 answer from a Bloom filter mean? - The element is definitely absent.
