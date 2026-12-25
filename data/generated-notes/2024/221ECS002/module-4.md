# Cloud Computing (221ECS002) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module examines security and trust in the cloud: the shared-responsibility model, the main threats, the controls that mitigate them, and the compliance and reliability frameworks that customers rely on.

## Shared responsibility and threat landscape
Security duties are split between provider and customer:

- The **provider** secures the physical facility, hypervisor and managed service internals.
- The **customer** secures identities, data, configurations, OS patches (IaaS) and applications.

Major threats:

- Misconfiguration of storage or access policies (a leading cause of breaches).
- Credential theft, phishing and account takeover.
- Insecure APIs and multi-tenancy escapes.
- Denial of service, data breaches, insider threats, and supply-chain compromise.
- Multi-tenancy raises isolation concerns: a hypervisor or container escape would expose other tenants, which is why providers patch aggressively and customers are advised to isolate sensitive workloads.

**Exam tip:** Use a concrete example: an open S3 bucket is a customer-side misconfiguration even though the storage service itself is secure.

## Identity and access management (IAM)
- Authentication (who you are) versus authorisation (what you may do).
- Least privilege, role-based access control (RBAC), attribute-based policies, multi-factor authentication.
- Federated identity (SAML, OAuth 2.0, OpenID Connect) and service accounts.
- Key management: secrets managers, hardware security modules (HSM), envelope encryption.

## Data protection and network security
- Encryption in transit (TLS) and at rest (AES-256, managed keys).
- Virtual private clouds, security groups, WAF, DDoS protection, private endpoints.
- Logging and monitoring (audit trails), intrusion detection, and incident response plans.

## Compliance, privacy and reliability
- Standards: ISO/IEC 27001, SOC 2, PCI-DSS, HIPAA, GDPR-type privacy laws.
- Privacy: data residency, consent, and the cloud-act/jurisdiction questions.
- Reliability: SLAs define uptime targets; design for failure with redundancy, multi-AZ, health checks and chaos testing.
- Service availability is usually expressed as "n nines": 99.9% allows ~8.8 h/year downtime; 99.99% ~53 min/year.

**Exam tip:** Compute downtime from a percentage: (1 - 0.999) x 365 x 24 hours.

## Quick self-check
1. Who patches the guest OS in IaaS? - The customer.
2. What is least privilege? - Granting only the permissions needed for the task, nothing more.
3. How much yearly downtime does 99.95% allow? - About 4.4 hours.
