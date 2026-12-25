# IoT Architecture (MNCST429) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module follows IoT data after collection, explains how an IoT system is secured end to end, and shows how the architecture supports real applications. It closes with criteria for evaluating an architecture.

## Data pipeline
The main stages are ingestion (brokers, gateways), validation and cleaning, stream processing (windowing, aggregation, complex-event processing), storage (time-series database, object store, data lake), analytics and machine learning, and finally visualisation or actuation.

IoT data is high-volume, high-velocity, time-ordered and often noisy; the traditional "variety and veracity" dimensions matter as much as volume. Example: to smooth sensor noise, compute a rolling average over a five-minute window - a windowed aggregation that is cheap on a stream processor and expensive to redo on raw history later.

## Digital twins
A digital twin is a synchronised virtual model of a physical asset, fed by telemetry. Uses include simulation, predictive maintenance, what-if analysis and remote monitoring. The architecture needs a model layer, a mapping layer from telemetry to model state, and - if commands flow back - a bidirectional interface with safety checks.

## Security architecture
The goals are confidentiality, integrity and availability, plus privacy, authenticity and non-repudiation. Threats appear at every layer: weak device credentials and insecure updates at the device, eavesdropping and man-in-the-middle attacks on the network, and API abuse or data breaches in the platform.

Typical controls:
- Secure boot and a hardware root of trust.
- Unique device identity with certificates.
- Mutual TLS or DTLS for transport security.
- Key rotation and secure key storage.
- Signed over-the-air updates with rollback protection.
- Network segmentation and least-privilege access.
- Anomaly monitoring and audit logging.
- Privacy controls such as data minimisation and retention limits.

Defence in depth means overlapping, independent controls so that a single failure does not compromise the whole system. A checklist of common IoT weaknesses - default passwords, insecure services, poor update mechanisms, privacy leaks - is useful during design reviews.

## Application domains
Smart homes and buildings (comfort, energy, safety), industrial IoT (predictive maintenance, process control), agriculture (soil, irrigation, livestock), healthcare (wearables, remote monitoring), transportation (fleets, vehicles), smart cities (lighting, parking, utilities) and energy (smart meters and grids).

## Evaluating an architecture
Useful criteria are scalability, availability and reliability, latency, security, interoperability, maintainability, energy efficiency, total cost of ownership and standards compliance. A strong evaluation names measurable requirements and shows how each tier meets them, rather than listing adjectives.

**Exam tip:** Structure a security answer as "threats by layer -> controls by layer -> design principles", and always mention defence in depth and least privilege.

## Quick self-check
1. Why are time-series databases used for sensor data? -> They index by timestamp and handle high write rates and time-range queries efficiently.
2. What is defence in depth? -> Layering independent security controls so that one failure does not breach the system.
3. Name three criteria for evaluating an IoT architecture. -> Scalability, latency and security (also availability, cost and maintainability).
