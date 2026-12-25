# Cloud Computing (CST423) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces cloud computing as a model for delivering computing resources over a network, describes the deployment and service types, and explains the architecture behind a cloud. It also covers how a cloud is modelled and designed.

## Cloud computing: definition and types
Cloud computing is the on-demand delivery of computing resources - servers, storage, networks, databases, software - over the internet, paid for on a metered basis. Its defining characteristics are on-demand self-service, broad network access, resource pooling, rapid elasticity, and measured service.
- **Deployment models:**
  - **Public cloud:** resources owned by a provider and shared by many customers (e.g. AWS, Azure, Google Cloud).
  - **Private cloud:** dedicated to one organisation, on or off premises.
  - **Community cloud:** shared by organisations with common requirements.
  - **Hybrid cloud:** a composition of two or more models, linked by portable data and applications.
- **Service models:** IaaS (infrastructure), PaaS (platform), SaaS (software), sometimes with FaaS at the serverless edge.

## Working of cloud computing
A user interacts with a front-end (browser or client application) that sends requests over the internet to the provider's back-end: application servers, compute, storage, and a management layer. The management layer allocates resources, meters usage, enforces authentication, and balances load. The key idea is that the user sees an abstraction - a service - while physical resources are pooled and virtualised behind it.

## Cloud computing architecture
- **Front end:** the client interface (thin or thick client).
- **Back end:** the provider's servers, storage, and virtualised resources.
- **Network:** usually the public internet or a dedicated link.
- **Service management:** middleware for resource allocation, scheduling, monitoring, security and billing.
- **Cloud technology** includes virtualisation, distributed storage, web services (SOAP/REST), multi-tenancy, and autoscaling.
- **Cloud architecture** is typically layered: physical infrastructure -> virtualisation -> platform -> application services. Multi-tenancy and isolation are central design concerns.
- **Cloud modelling and design** means choosing a reference architecture, defining service interfaces, deciding on data placement and consistency, and planning for elasticity, fault tolerance and cost. Modelling tools describe workloads and estimate capacity before deployment.

**Exam tip:** Draw the layered architecture (front end, network, back end, management) and label the service models.

## Quick self-check
1. **Name the five essential characteristics of cloud computing.** On-demand self-service, broad network access, resource pooling, rapid elasticity, measured service.
2. **Which service model provides a runtime without managing servers?** PaaS (FaaS goes further into serverless).
3. **What distinguishes a hybrid cloud?** It combines two or more deployment models (typically private plus public) with portability between them.
