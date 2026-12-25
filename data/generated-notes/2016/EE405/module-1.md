# Electrical System Design (EE405) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the statutory and standards foundation of electrical installation design: the Indian Standards that govern wiring and earthing, the legal framework of the Electricity Act and supply code, the components of a low-voltage wiring system, and the protective devices that keep installations safe.

## Indian Standards for electrical installations
- **IS 732** - Code of Practice for Electrical Wiring Installations: the basic wiring code covering circuits, conductor sizing, protection, switching and earthing.
- **IS 3043** - Code of Practice for Earthing: methods of earthing, earth electrode design, earth resistance values and measurement.
- **IS 2026** - Power Transformers: ratings, construction, testing and performance.
- **IS 3646 Parts 1 & 2** - Code of Practice for Interior Illumination: illumination levels and lighting design for interiors.
- **IS 5216 Parts 1 & 2** - Recommendations for Safety of Buildings and Structures with respect to Electrical Installations.

These standards are not optional style guides - the Electricity Rules make compliance a legal requirement, and designers cite them in specifications and test documents.

## Electricity Act and Supply Code
- The **Indian Electricity Act 1910** was the original licensing and supply law; the **Electricity Act 2003** replaced the regulatory framework, established the Central Electricity Authority and state commissions, and defined supply, distribution and consumer rights.
- The **Electricity Supply Code 2014** is issued by each state commission under the 2003 Act. It governs application for connection, security deposit, metering, tariff categories, disconnection and consumer rights.
- **NEC** here means the **National Electrical Code** (BIS, SP 30), the harmonised Indian code for wiring, protection and installation practice.

**Exam tip:** Distinguish the standards (technical codes such as IS 732) from the Act (law) and the Supply Code (distribution practice).

## LT wiring components and selection
A low-voltage installation is built from service cable, energy meter, main switch, distribution board, sub-circuits, switches, sockets and final outlets.
- **Cables/wires:** selected by current rating (ampacity), voltage drop, insulation (PVC/XLPE) and installation method (conduit, buried, tray). Conductor size follows load current with derating for grouping and ambient temperature.
- **Switches:** rated for the load, with DP/TP selection for isolating phases and neutral.
- **Distribution box/board:** sized for the number of ways, spare capacity and phase balancing.
- **Metering:** single-phase or three-phase energy meters, CT-operated for large loads; smart meters now replace electromechanical types.
- **Star rating and labelling:** BEE star labels indicate energy efficiency of appliances and equipment (more stars means lower energy use), helping compare products and estimate running cost.

## Protective devices
- **Fuse:** a calibrated fusible element melts on overcurrent; cheap and fast, but needs replacement and has uncertain characteristics.
- **MCB (Miniature Circuit Breaker):** thermal-magnetic trip for overload and short circuit, resettable, with B/C/D curve types for different inrush currents.
- **MCCB (Moulded Case Circuit Breaker):** higher ratings with adjustable trips, used at distribution and motor feeders.
- **ELCB/RCCB:** earth-leakage protection. An ELCB senses earth potential (voltage-operated) or residual current; an RCCB senses residual current (30 mA for personnel protection) and disconnects quickly.
- **Isolator:** a no-load disconnecting switch providing visible isolation for maintenance; it must not break load current.

Coordination between these devices (selectivity) ensures the device nearest a fault trips first without shutting down the whole installation.

## Quick self-check
1. Which IS code covers earthing? - IS 3043.
2. Difference between MCB and MCCB? - MCCB has higher ratings and adjustable trips; MCB is miniature with fixed thermal-magnetic curves.
3. Why use an RCCB with an MCB? - The MCB protects against overcurrent; the RCCB protects people against earth leakage/residual current.
