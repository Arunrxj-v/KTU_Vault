# IOT AND APPLICATIONS (MRT414) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Distinguishes IoT from M2M, introduces software-defined networking and network function virtualisation as IoT enablers, describes smart objects, and covers wireless sensor networks with their communication protocols and design criteria.

## M2M (Machine-to-Machine)
- Direct communication between machines, sometimes through a gateway, often using proprietary or point-to-point links.
- Typically closed, hardware-centric and single-purpose (a vending machine reporting stock to its depot).
- Uses cellular or serial links with little or no cloud analytics.

## Difference between IoT and M2M
- **M2M:** device-to-device, point-to-point, usually a closed system, hardware-focused.
- **IoT:** many-to-many through IP/cloud, open and heterogeneous, software- and data-centric, supporting analytics and applications.
- IoT generally builds on M2M connectivity but adds naming, management, security and cloud services.

## SDN and NFV for IoT
- **SDN (Software-Defined Networking):** separates the control plane from the data plane; a central controller programs switches, so the network can be reconfigured per application - ideal for dynamic IoT traffic.
- **NFV (Network Function Virtualisation):** runs network functions (firewalls, gateways) as software on commodity hardware instead of dedicated appliances; faster deployment, lower cost, easier scaling.
- Together they provide programmable, virtualised infrastructure for large, changing IoT deployments.

## Smart Objects: The "Things" in IoT
- A smart object = processor + sensor/actuator + communication interface + power + software.
- **Sensors** convert a physical quantity into an electrical signal (temperature, pressure, light).
- **Actuators** convert an electrical command into physical action (motor, valve, relay).
- Smart objects can be tiny tags, embedded controllers or full edge computers; intelligence may be local or remote.

## Sensor Networks
- **Wireless Sensor Networks (WSNs):** spatially distributed nodes that sense, process and forward data to a sink or base station.
- Constraints: limited energy, memory, computation and bandwidth; nodes are often unattended.
- Topologies: star, tree, mesh; routing and duty cycling stretch battery life.

## Communication Protocols for WSNs
- **802.15.4-based:** ZigBee, 6LoWPAN - low power, low data rate, mesh capable.
- **Bluetooth Low Energy:** short range, very low power, star topologies.
- **Wi-Fi:** higher bandwidth and power, infrastructure networks.
- **LoRaWAN / NB-IoT:** long range, very low power, for wide-area sensing.
- Protocol choice balances range, data rate, energy and reliability.

## Connecting Smart Objects and Communication Criteria
- Criteria for judging a protocol: **range, bandwidth/data rate, energy, cost, reliability/determinism, scalability, security and interoperability**.
- Gateways bridge constrained local networks (6LoWPAN, ZigBee) to the Internet.

**Exam tip:** A comparison table of IoT versus M2M and a list of protocol-selection criteria are very common short-answer questions.

## Quick self-check
1. Give two differences between M2M and IoT. - M2M is point-to-point and closed; IoT is many-to-many over IP/cloud and data-centric.
2. What problem does NFV solve? - It replaces dedicated network appliances with software functions on commodity hardware, cutting cost and deployment time.
3. Name three constraints of a WSN node. - Energy, memory/computation and bandwidth.
