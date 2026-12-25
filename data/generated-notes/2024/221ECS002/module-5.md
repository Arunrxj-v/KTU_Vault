# Cloud Computing (221ECS002) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the modern cloud-native stack: containers and orchestration, microservices, serverless computing and the DevOps practices that deliver and operate them. It ends with a look at emerging trends.

## Containers and orchestration
- A **container** packages an application with its dependencies but shares the host kernel, giving lightweight isolation (namespaces for isolation, cgroups for limits).
- Containers start in seconds, are portable and use far less overhead than VMs.
- **Docker** popularised the image format; an image is a layered, immutable filesystem plus metadata.
- **Kubernetes** orchestrates containers: pods (scheduling units), deployments (replicas), services (networking), and autoscaling. The control plane (API server, scheduler, etcd) manages worker nodes.
- Registries store and distribute images.

**Exam tip:** Compare VM vs container in a table: isolation level, startup time, size, guest OS, density.

## Microservices and cloud-native design
- Applications split into independently deployable services communicating over APIs or messaging.
- Benefits: independent scaling and deployment, technology diversity, fault isolation.
- Costs: operational complexity, network latency, distributed tracing needs.
- Supporting patterns: API gateway, service discovery, circuit breakers, load balancing, event-driven messaging.

## Serverless computing
- **FaaS:** run functions on demand without managing servers; scale to zero; billed per invocation and duration (e.g. AWS Lambda, Google Cloud Functions).
- **BaaS:** managed backends such as auth, queues and databases.
- Trade-offs: reduced ops burden versus cold starts, execution limits, vendor lock-in and harder debugging.
- Event sources: HTTP, queues, storage events, schedules.

**Exam tip:** Explain "scale to zero" and "pay only when running" as the defining economics of serverless.

## DevOps and delivery
- CI/CD pipelines automate build, test, and deployment.
- Infrastructure as code (Terraform, CloudFormation) makes environments reproducible and reviewable.
- Observability = metrics + logs + traces; SLOs and error budgets guide operations.
- Blue-green and canary releases reduce deployment risk.

## Trends
Edge computing, hybrid and multi-cloud portability, AI/ML platform services, GPU clouds, confidential computing, green cloud energy management, and FinOps cost discipline.

## Quick self-check
1. What does a container share with the host that a VM does not? - The kernel.
2. What is a cold start in serverless? - The delay when a function instance must be initialised before serving a request.
3. Name two benefits of infrastructure as code. - Reproducibility and version-controlled, reviewable changes.
