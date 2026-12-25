# Cloud Computing (CST423) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module examines the service side of cloud computing - the elements that make up a cloud offering and the ways services are classified - and then the security risks that come with outsourcing data and computation.

## Cloud computing elements
A cloud service is assembled from several elements:
- **Compute:** virtual machines, containers, functions.
- **Storage and databases:** object, block and file storage; relational and NoSQL databases.
- **Networking:** virtual networks, load balancers, DNS, firewalls, CDNs.
- **Platform services:** queues, message brokers, identity, monitoring, logging.
- **Management:** provisioning, orchestration, billing and metering, SLA monitoring.
These elements are exposed through APIs and assembled into services; the provider manages the physical layer while the customer manages what it configures.

## Understanding services and applications by type
Services are classified by the abstraction level they expose:
- **IaaS:** raw compute, storage and network; the customer manages the OS and applications.
- **PaaS:** a managed runtime, database and middleware; the customer deploys code.
- **SaaS:** a complete application accessed by users (email, CRM, document editing).
- **FaaS/serverless:** event-driven functions with automatic scaling and per-invocation billing.
- **Storage and database as a service**, **container as a service** (Kubernetes), and **AI/ML as a service** are further categories.
- **Cloud services** can also be classified as public, private or hybrid from the delivery viewpoint, and as consumer or business oriented.

The choice depends on control, portability, operational effort and cost: IaaS gives the most control, SaaS the least effort.

## Risks in cloud computing
- **Data breaches and leaks** from misconfiguration or weak access control.
- **Loss of control** over data location, retention and deletion.
- **Vendor lock-in** from proprietary APIs and data formats.
- **Multi-tenancy risks:** side-channel attacks, noisy neighbours, isolation failures.
- **Insider threats** at the provider, and insecure APIs.
- **Account hijacking** through weak credentials or phishing.
- **Availability risks:** outages, DDoS attacks, and dependence on the network.
- **Compliance and legal risks:** data residency, privacy regulations, audit access.
- **Shared responsibility:** the provider secures the cloud; the customer secures what it puts in it (identities, data, configurations).

## Data security in the cloud
- **Confidentiality:** encryption at rest and in transit, key management (customer-managed keys), tokenisation.
- **Integrity:** checksums, versioning, immutable backups, digital signatures.
- **Availability:** replication, backups, disaster recovery across regions.
- **Access control:** least privilege, role-based access control, multi-factor authentication, auditing.
- **Privacy:** data minimisation, anonymisation, retention policies and contractual guarantees.
- Encryption alone is not enough: key custody and identity management determine real security.

## Cloud security services
Providers offer managed security services:
- Identity and access management (IAM), single sign-on and MFA.
- Network security: security groups, WAF, DDoS protection, VPN and private links.
- Data protection: KMS/HSM key services, secrets managers, certificate services.
- Monitoring and threat detection: SIEM, log aggregation, anomaly detection.
- Compliance and governance: policy engines, audit logs, posture management.
- Backup and disaster recovery services.

**Exam tip:** Structure answers as risk -> control -> provider service; it covers both halves of the syllabus.

## Quick self-check
1. **Who is responsible for securing data in the cloud?** The customer, under the shared responsibility model; the provider secures the infrastructure.
2. **Give two examples of vendor lock-in.** Proprietary APIs and non-standard data formats.
3. **Name two cloud security services.** IAM with MFA, and key management (KMS/HSM).
