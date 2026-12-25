# PLC and Distributed Control Systems (RAT423) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module looks inside the DCS: how local control units communicate, what a control communication system requires, and how operators and engineers interact with it. It introduces HART and fieldbus, smart field devices (wired and wireless), OPC, and ends with automation case studies.

## LCU communication facilities
The local control unit communicates with its I/O, with other controllers and with operator stations. Facilities include peer-to-peer and redundant networks, deterministic protocols, time synchronisation and diagnostics. Communication inside a DCS is typically redundant to preserve availability.

## Communication system requirements
- Determinism - a bounded worst-case response time for control.
- Reliability and redundancy.
- Security against unauthorised access.
- Interoperability with standard protocols.
- Scalability and adequate bandwidth.
- Data integrity and accurate time stamping.

## Architectural issues
- Redundancy of network, controller and power.
- Centralised versus distributed databases.
- Interoperability and gateways between protocols.
- Segmentation of the control network from the plant and enterprise network.
- Migration from proprietary to open systems without losing availability.

## Operator displays and interfaces
Operator displays include overview graphics, faceplates, alarm summaries, trends, group displays and reports. Good HMI design uses a clear hierarchy, consistent colour, prioritised alarms and minimal clutter.

**Operator interfaces** are consoles with keyboard, mouse or touch. **Engineering interfaces** are programming, configuration, database and diagnostics tools, often on a separate station with controlled access.

## HART protocol
HART (Highway Addressable Remote Transducer) superimposes a digital signal on the 4-20 mA analog loop using frequency-shift keying. It carries device data, diagnostics and configuration while the analog value continues to control. It can be point-to-point or multidrop. Advantages: it uses existing wiring; limitation: low speed.

## Fieldbus
A fieldbus is a digital, multi-drop network for field devices. It replaces point-to-point analog wiring and transfers both the process value and its status. Examples are PROFIBUS PA, Foundation Fieldbus and CAN-based buses. Benefits are less wiring, device diagnostics and interoperability; design must consider power, topology and segment length.

## Smart field devices with DCS
Smart devices contain microprocessors for measurement, diagnostics and configuration. Wired smart devices (HART or fieldbus) connect to DCS I/O or remote I/O. Wireless devices use WirelessHART, ISA-100 or similar; they suit remote or difficult locations but need security, battery management and reliable gateways.

## OLE for Process Control (OPC)
OPC is a standard software interface for exchanging process data between applications and control systems. Classic OPC uses COM/DCOM (DA, HDA, A&E); OPC UA is platform-independent with built-in security and information modelling. It lets HMI, historian and analytics software connect to any vendor's system.

## Case studies
- **Conveyor automation using PLC, SCADA and electrical drive** - sensors detect items, the PLC sequences the conveyor, the drive controls motor speed and SCADA monitors production.
- **Inspection automation using sensors, PLC and SCADA** - sensors measure quality, the PLC rejects faulty items and SCADA records counts and alarms.
- **Simple water management system using PLC, SCADA and drive** - level sensors and pumps maintain tank levels, a variable-frequency drive controls pump speed and SCADA displays levels and alarms.

## Quick self-check
1. What is HART? - A digital signal superimposed on a 4-20 mA analog loop for device data and configuration.
2. Give two benefits of a fieldbus. - Reduced wiring and device diagnostics.
3. What is OPC used for? - Standard data exchange between control systems and software applications.
