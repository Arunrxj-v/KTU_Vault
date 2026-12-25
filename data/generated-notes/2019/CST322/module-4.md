# Data Analytics (CST322) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces big data: what it is, how it is practised in analytics, representative applications (credit risk modelling and business process analytics), and the MapReduce/Hadoop model including writing and executing a Hadoop MapReduce program.

## Big Data Overview
Big data is data too large, varied or fast-moving for traditional tools. It is commonly described by the Vs:
- **Volume** - terabytes and beyond.
- **Velocity** - streaming, real-time arrival.
- **Variety** - structured, semi-structured (JSON, XML) and unstructured (text, images).
- **Veracity** - uncertainty and noise in the data.
- **Value** - usefulness extracted from it.
The state of the practice in analytics combines distributed storage, parallel computation, data science tooling and cloud services.

## Example Applications
- **Credit Risk Modeling:** banks use historical customer data to estimate the probability of default, using classification models built on payment history, income and outstanding balances. Big data adds alternative signals (transaction flows, social and behavioural data) and requires careful preprocessing, class-imbalance handling and regulated, interpretable models.
- **Business Process Analytics:** event logs from enterprise systems are mined to discover actual processes, detect bottlenecks and deviations, and predict outcomes - connecting data analytics with process improvement.
**Exam tip:** Be able to relate each application to the analytics type (predictive for credit risk, descriptive/diagnostic for process analytics).

## Big Data Analytics with MapReduce
MapReduce is a programming model for processing large data sets in parallel across a cluster. It has three stages:
1. **Map** - each input record is converted by a mapper into intermediate (key, value) pairs.
2. **Shuffle and sort** - the framework groups all values sharing a key.
3. **Reduce** - a reducer aggregates the grouped values into final output.

The canonical word-count example: map emits (word, 1) for every word; reduce sums the counts per word. The model hides scheduling, fault tolerance and data distribution from the programmer, and it scales horizontally.

## Apache Hadoop
Hadoop is the open-source ecosystem implementing this model:
- **HDFS** - Hadoop Distributed File System: blocks replicated across nodes, a NameNode tracks metadata while DataNodes store blocks.
- **MapReduce (YARN)** - the execution framework; YARN manages resources with ResourceManager, NodeManager and application masters.
- **Common** - shared libraries and configuration.
**Exam tip:** HDFS favours large sequential writes and streaming reads; replication (default factor 3) provides reliability and locality for computation.

## Developing and Executing a Hadoop MapReduce Program
Typical Java workflow:
1. Write mapper and reducer classes (extending Mapper and Reducer, with typed key/value classes such as Text and IntWritable).
2. Write a driver that creates a Job, sets the input/output paths, mapper, reducer and output key/value types.
3. Compile into a JAR.
4. Place input in HDFS (`hdfs dfs -put`).
5. Run with `hadoop jar your.jar DriverClass input output`.
6. Inspect results in HDFS (`hdfs dfs -cat output/part-r-00000`).
Streaming with Python is also possible via `hadoop jar hadoop-streaming.jar`. Output directories must not already exist; a job failed partway can be diagnosed from the application logs.

## Quick self-check
1. What are the three stages of MapReduce? - Map, shuffle/sort, reduce.
2. What is HDFS replication for? - Fault tolerance and data-local computation.
3. In word count, what key-value pairs does the mapper emit? - (word, 1) for each occurrence.
