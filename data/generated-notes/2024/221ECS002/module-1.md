# Cloud Computing (221ECS002) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module defines cloud computing, explains the essential characteristics and service/deployment models, and places it in the history of distributed computing. It also introduces the actors and economics of the cloud.

## Definition and essential characteristics
Cloud computing is a model for enabling ubiquitous, convenient, on-demand network access to a shared pool of configurable computing resources that can be rapidly provisioned and released with minimal management effort.

The NIST definition lists five essential characteristics:

- **On-demand self-service** - provision servers, storage or apps without human interaction with the provider.
- **Broad network access** - available over the network from heterogeneous clients.
- **Resource pooling** - multi-tenant sharing of the provider's resources.
- **Rapid elasticity** - scale out or in automatically, appearing unlimited to the customer.
- **Measured service** - pay-per-use metering (compute-hours, GB, requests).

**Exam tip:** Learn the five characteristics plus three service models and four deployment models - the classic 5-3-4 answer structure.

## Service models
- **IaaS** (Infrastructure as a Service): virtual machines, storage, networks - user manages the OS and applications (e.g. EC2, OpenStack).
- **PaaS** (Platform as a Service): runtime, middleware, databases - user deploys code (e.g. App Engine, Heroku).
- **SaaS** (Software as a Service): complete applications (e.g. webmail, CRM).
- Related "XaaS": FaaS (functions), DBaaS, STaaS, MLaaS.

**Exam tip:** Use the responsibility matrix - who manages what - to compare the models.

## Deployment models
- **Public** - shared provider infrastructure, open to anyone.
- **Private** - dedicated to one organisation, on-premises or hosted.
- **Hybrid** - combination, e.g. sensitive data private, bursting to public.
- **Community** - shared by organisations with common requirements.

## History and economics
Cloud builds on distributed systems, grid and utility computing. Key enablers: cheap commodity hardware, broad internet access and virtualization. Economics rest on:

- Converting capital expenditure (CAPEX) into operating expenditure (OPEX).
- Economies of scale, elastic capacity and multi-tenancy.
- The trade-off: convenience and low entry cost versus lock-in, ongoing spend and data governance concerns.

## Quick self-check
1. List the five NIST characteristics. - On-demand self-service, broad network access, resource pooling, rapid elasticity, measured service.
2. Which service model gives the most control to the user? - IaaS.
3. What is a hybrid cloud? - A combination of public and private clouds with orchestration between them.
