# IoT Architecture (MNCST429) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module presents the standard reference models used to describe IoT systems. It compares the three-tier and five-tier views, maps them to formal standards such as ITU-T Y.2060, IoT-A and oneM2M, and explains how data flows through the layers.

## Three-tier architecture
The classic model has three layers:
- Perception (device) layer: sensors, actuators and embedded controllers that interact with the physical world.
- Network layer: gateways, access networks and the internet that transport data.
- Application layer: services, dashboards and business logic that consume the data.

Its strength is simplicity and clear separation of physical, transport and software concerns. Its weakness is that it hides edge processing and business-level concerns inside a single application layer.

## Five-tier architecture
A common extension adds two layers:
1. Perception layer.
2. Transport layer.
3. Processing layer: storage, stream analytics, aggregation and decision logic.
4. Application layer: domain services and user-facing apps.
5. Business layer: business models, reports, dashboards for decision makers and governance.

Some textbooks instead use four layers (perception, network, middleware, application) plus a cross-cutting management and security plane. All of these are views of the same system; the right one depends on what you want to emphasise.

## Formal reference models
- ITU-T Y.2060 defines IoT as a global infrastructure and describes four levels (device, communication network, IoT service support, application) together with management and security capabilities.
- IoT-A produced an Architectural Reference Model with a domain model (physical entity, virtual entity, device, resource, service, user), plus functional, information and deployment views. Its key idea is that services expose resources and virtual entities represent things in the digital world.
- oneM2M defines a horizontal common service layer. Applications are AEs (Application Entities), services are provided by CSEs (Common Services Entities), and underlying networks are NSEs (Network Services Entities). Data is organised in a resource tree, which makes it easy to think of the platform as a RESTful database of resources.

## Architectural styles
Service-oriented architecture exposes capabilities as reusable, discoverable services. Event-driven architecture reacts to streams of events, typically through publish/subscribe. Microservices decompose the platform into independently deployable pieces. Lambda architecture separates a batch path from a speed path for analytics. The choice depends on latency requirements, data volume and team structure.

## Example: mapping a smart farm
Soil sensors (perception) feed a LoRaWAN gateway (transport). The cloud rules engine validates and aggregates readings (processing). An irrigation app opens valves (application), and a yield-forecast report informs planning (business). Notice that the same data supports both a real-time action and a long-term decision.

**Exam tip:** Be ready to draw both the three-tier and five-tier diagrams and to place a component (MQTT broker, fog node, dashboard) in the correct layer.

## Quick self-check
1. Which layers appear in the five-tier model but are folded into the application layer of the three-tier model? -> The processing and business layers.
2. What is a virtual entity in IoT-A? -> A digital representation of a physical entity, exposed through services.
3. In oneM2M, what does CSE stand for? -> Common Services Entity.
