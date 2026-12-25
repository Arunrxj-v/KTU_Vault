# Cloud Computing (CST423) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module looks at the tools and platforms used to build and operate clouds, with Apache Hadoop as the data-processing example, and at the practical problem of migrating applications to the cloud. It ends with the major provider ecosystems: Microsoft, Google and Amazon.

## Tools and technologies for cloud
- **Virtualisation and orchestration:** hypervisors, Kubernetes, Terraform, Ansible.
- **Development and deployment:** Docker, CI/CD pipelines, serverless frameworks.
- **Data:** distributed file systems, NoSQL stores, stream processing.
- **Monitoring and operations:** metrics, logging, tracing, cost management.
- **Cloud tools** are either provider-native (AWS CLI, Azure Portal, gcloud) or open-source and portable (OpenStack, Kubernetes, Hadoop).

## Apache Hadoop
Hadoop is an open-source framework for distributed storage and batch processing of large datasets:
- **HDFS (Hadoop Distributed File System):** data is split into blocks (default 128 MB) and replicated (default three copies) across machines; a NameNode tracks metadata and DataNodes store blocks. It tolerates node failures.
- **MapReduce:** a programming model with a *map* phase (process each record into key-value pairs) and a *reduce* phase (aggregate by key); shuffle and sort connect them. A word-count program is the canonical example.
- **YARN:** the resource manager that schedules applications across a cluster.
- **Ecosystem:** Hive (SQL-like queries), HBase (NoSQL), Pig, Spark (in-memory, faster than MapReduce), HCatalog, ZooKeeper.
- Limitations: batch-oriented, high latency, not ideal for many small files; cloud object stores and Spark often replace parts of it.

**Exam tip:** Draw the HDFS architecture (NameNode + DataNodes) and explain replication; that is the standard question.

## Moving applications to the cloud
Migration strategies are often summarised as:
- **Rehost** (lift and shift): move the application unchanged to cloud VMs.
- **Replatform:** adopt managed services without changing the core architecture.
- **Refactor/re-architect:** redesign for cloud-native properties such as elasticity and microservices.
- **Repurchase:** switch to a SaaS product.
- **Retain** or **retire:** keep or decommission the application.

Planning considers dependency mapping, data migration, latency, licensing, security, downtime and rollback. A staged migration with parallel operation reduces risk. Cloud-native redesign gives the most benefit but the highest effort.

## Provider ecosystems
- **Microsoft Cloud Services:** Azure provides IaaS/PaaS/SaaS, including virtual machines, Azure SQL, App Service, Functions, Blob Storage, and Microsoft 365/Outlook as SaaS. It integrates with Windows Server and Active Directory.
- **Google Cloud Applications:** Google Cloud Platform (Compute Engine, App Engine, Cloud Storage, BigQuery, Kubernetes) plus consumer applications such as Gmail, Google Docs and Drive. It is known for data analytics and container tooling.
- **Amazon Cloud Services:** AWS pioneered the public cloud: EC2 (compute), S3 (object storage), RDS (databases), Lambda (serverless), EKS (Kubernetes), CloudFront (CDN), IAM. It has the widest service catalogue.

The three providers share the same core concepts (regions, zones, virtual networks, identity, metered pricing), so the concepts transfer even though the names and APIs differ.

## Quick self-check
1. **What are the two core components of Hadoop?** HDFS for distributed storage and MapReduce (with YARN) for processing.
2. **What is "lift and shift"?** Rehosting an application on cloud infrastructure with minimal changes.
3. **Name equivalent compute services in AWS, Azure and GCP.** EC2, Azure Virtual Machines, and Google Compute Engine.
