# PLC and Distributed Control Systems (RAT423) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module explains SCADA (supervisory control and data acquisition) and the distributed control system (DCS): their fundamentals, components, communication, master stations and software, and how they interface with PLCs and field devices. It also compares SCADA and DCS architectures.

## SCADA fundamentals
SCADA gathers data from field devices and supervises processes that are often geographically distributed. It provides monitoring, alarms, trends and operator control, while the actual loop control usually remains in PLCs and RTUs.

Functions: data acquisition, supervisory control, alarm handling, historical logging, reporting and HMI display.

## Types and open systems
- **Monolithic** - traditional, vendor-specific.
- **Distributed** - multiple stations.
- **Networked/open** - standard protocols and hardware from several vendors, easier to integrate and expand.

An open system is interoperable, portable and scalable; advantages are lower cost, no vendor lock-in and easier upgrades. It needs standard protocols and careful security.

## Building blocks of SCADA
- Field devices and sensors
- Remote terminal units (RTUs) or PLCs
- Communication network
- Master station (server plus HMI)
- Data storage and applications

**RTU:** a rugged field device at a remote site that collects sensor data, performs local logic, stores data during outages and communicates with the master.

**HMI subsystem:** the operator interface - graphic displays, alarms, trends, faceplates and reports.

## SCADA communication systems
Media include cable, fiber, radio, cellular and satellite. Protocols include Modbus, DNP3, IEC 60870-5, OPC UA and MQTT. Requirements are reliability, latency, security and coverage. Security matters because SCADA can control critical infrastructure - use firewalls, network segmentation and authentication.

## Master station
- **Software components:** database/historian, HMI, alarm manager, communication drivers, reports and configuration.
- **Hardware components:** servers, operator workstations, network equipment and UPS.
- **Server systems:** primary and redundant servers for availability.
- **Small, medium and large master stations:** from one workstation and a few thousand tags to redundant servers with many clients.
- **Software architecture:** client-server, a real-time database, protocol drivers and web or mobile clients.
- **Interfacing:** SCADA connects to PLCs, drives and field devices through protocol drivers and gateways.

## DCS: architecture and comparison
A DCS controls a plant with control distributed among local controllers and integrated operator stations.

Architecture: field devices → local control units (LCUs) → communication network → operator/engineering stations → plant network.

- **LCU (local control unit):** performs control at the process level and can survive network faults.
- **Process interfacing:** analog and digital I/O with signal conditioning and isolation.
- **Communication facilities:** redundant plant-wide networks.
- **Function blocks:** PID, logic, arithmetic, sequence and advanced control.

**SCADA vs DCS:** SCADA is optimised for dispersed monitoring and supervisory control with a central master; a DCS is optimised for continuous process control in one plant, with distributed control and high availability. The distinction is blurring as both adopt Ethernet and standard protocols.

**Exam tip:** Compare on the axes of geography, control location, redundancy, typical industry and protocol.

## Quick self-check
1. What does an RTU do? - Collects data at a remote site, performs local logic and communicates with the master station.
2. Give two advantages of an open SCADA system. - Interoperability and scalability at lower cost, without single-vendor lock-in.
3. How does a DCS differ from SCADA architecturally? - A DCS distributes control across local controllers within one plant; SCADA supervises dispersed sites from a central master.
