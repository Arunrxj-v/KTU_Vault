# M A N A G E M E N T O F Software Systems (CST309) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module turns from building software to judging it: quality models, SQA activities, measurement and process improvement (CMMI, ISO 9001), then the delivery shift to cloud-based software and microservice architectures.

## Software Quality and the Software Quality Dilemma
Software quality is the degree to which a product satisfies stated and implied requirements - fitness for purpose plus conformance to specification.

- McCall's model groups attributes into product operations (correctness, reliability, efficiency, integrity, usability), product revision (maintainability, flexibility, testability) and product transition (portability, reusability, interoperability).
- Quality attributes conflict: security costs usability, flexibility costs performance.
- **The quality dilemma:** no product maximises every attribute; they are traded off against each other, cost and schedule according to stakeholder priorities.

## Achieving Software Quality
Quality is built into the process, not inspected in at the end.

- **Software Quality Assurance (SQA):** the planned, systematic activities that ensure the process produces quality products - preventive and process-based.
- **Elements of SQA:** standards, reviews and inspections, testing, configuration management, documentation, training, supplier control and measurement.
- **SQA tasks:** prepare an SQA plan; review the process and its work products; audit against standards; track non-conformances; report quality status to management.
- Verification asks "are we building the product right?"; validation asks "are we building the right product?".

## Software Measurement and Metrics
A software metric is a quantitative measure of a product, process or resource attribute.

- Product metrics: size (LOC, function points), complexity (cyclomatic number), defect density, reliability.
- Process metrics: effort, cycle time, defect-removal efficiency.
- Good metrics are objective, repeatable and actionable; they feed estimation, control and improvement.

## Software Process Improvement (SPI)
SPI systematically raises process capability, and through it product quality and predictability: assess the process, plan, implement, measure, repeat (the PDCA cycle). Frameworks assess what a process can achieve rather than prescribing tools.

## CMMI Process Improvement Framework
CMMI describes the characteristics of capable processes.

- Maturity levels: 1 Initial (ad hoc), 2 Managed (project discipline), 3 Defined (organisation-wide process), 4 Quantitatively managed (measured), 5 Optimising (continuous improvement).
- Process areas state goals and practices; appraisals rate the organisation against them.
- Higher maturity signals lower risk - a proxy, not a guarantee of good products.

**Exam tip:** memorise the five maturity levels in order - an easy two-mark question.

## ISO 9001:2000 for Software
ISO 9001 certifies an organisation's quality management system.

- Principles: customer focus, leadership, involvement of people, process approach, continual improvement, factual decision making, supplier relationships.
- It requires documented procedures, records, internal audits, management review and corrective action.
- Certification audits process documentation and its use - not the quality of individual products.

## Cloud-Based Software
- **Virtualisation** runs isolated virtual machines on one host via a hypervisor.
- **Containers** package an application with its dependencies and share the host kernel - lighter and faster than VMs, but less isolated.
- **Everything as a service:** IaaS (VMs, storage, networks), PaaS (runtimes, databases), SaaS (ready applications); each layer shifts management to the provider.
- Trade-offs: elasticity and pay-per-use versus lock-in, data governance and connectivity dependence.

## Microservices Architecture
- **Microservice:** a small, independently deployable service around one business capability, talking over lightweight protocols (HTTP/REST, gRPC, queues).
- **Microservices architecture:** versus a monolith, services scale and deploy independently, often with their own data stores; the cost is distributed complexity - discovery, API contracts, observability, eventual consistency.
- **Microservice deployment:** containers with orchestration (e.g. Kubernetes), CI/CD per service, API gateways and service meshes, central monitoring, logging and autoscaling.

**Exam tip:** be ready to contrast microservices with a monolith on scalability, deployment independence and operational complexity.

## Quick self-check
1. What is the software quality dilemma? - Attributes conflict, so they must be traded off against each other, cost and schedule.
2. List the CMMI maturity levels. - Initial, Managed, Defined, Quantitatively managed, Optimising.
3. What distinguishes IaaS from SaaS? - IaaS supplies infrastructure; SaaS supplies a finished application, with the provider managing more of the stack.
