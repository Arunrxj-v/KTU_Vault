# IoT Architecture (MNCST429) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module describes how computation is distributed across devices, gateways, edge nodes, fog clusters and the cloud. It explains the trade-offs that decide where processing happens and how the tiers cooperate to meet latency, bandwidth and reliability goals.

## Cloud computing in IoT
Cloud computing provides on-demand access to pooled compute and storage over a network, usually in three service models: IaaS (virtual machines and networks), PaaS (managed databases, brokers, runtimes) and SaaS (ready applications). An IoT cloud platform typically offers device management, message brokers, rules engines, time-series storage, dashboards and machine-learning APIs.

Strengths: elastic scale, rich analytics, global reach and low upfront cost. Weaknesses: wide-area latency, dependence on connectivity, bandwidth cost for raw streams, and data-residency or privacy concerns.

## Fog computing
Fog computing, popularised by Cisco in 2014, extends cloud services toward the edge of the network, close to the things. Its characteristics include low latency, location awareness, wide geographic distribution, support for mobility, dense local aggregation, and interplay with the cloud. A fog node is often a gateway, router, switch or local server. It can filter, aggregate, apply local policies, and keep working when the WAN is down.

## Edge computing
Edge computing is computation performed at or beside the data source: microcontrollers, single-board computers, industrial PCs or smart cameras. Typical workloads are filtering and compression, protocol conversion, closed-loop control, anomaly detection, privacy-preserving preprocessing and small ("tiny ML") models. Constraints include limited CPU and memory, battery or thermal limits, physical exposure and difficult remote management.

## Comparing the tiers
- Latency: edge is lowest, fog low to medium, cloud highest.
- Compute and storage: edge is limited, fog moderate, cloud virtually unlimited.
- Connectivity: edge and fog can operate locally offline; the cloud requires the WAN.
- Cost: cloud is pay-per-use; edge has upfront hardware and maintenance cost.
- Typical role: edge senses and acts; fog aggregates and decides locally; cloud trains, stores, orchestrates and serves global users.

## A placement rule of thumb
For each workload ask:
1. Does it need a response in milliseconds? -> edge.
2. Does it combine data from many local devices? -> fog.
3. Does it need long history, heavy model training or multi-site coordination? -> cloud.
4. Does it handle sensitive raw data? -> keep it local and send only derived results.

Example: a factory vibration monitor samples at high frequency at the edge, runs anomaly detection on a fog node, and forwards aggregates to the cloud where models are retrained on months of data.

**Exam tip:** Justify tier placement with three criteria: latency, bandwidth/data volume, and privacy or availability.

## Quick self-check
1. Give two reasons to process data at the edge instead of the cloud. -> Lower latency and reduced bandwidth/privacy exposure (also offline operation).
2. What distinguishes fog from edge computing? -> Fog is a distributed intermediate layer of nodes between edge devices and the cloud; edge is computation at or beside the device itself.
3. Which tier would train a deep-learning model on a year of data? -> The cloud.
