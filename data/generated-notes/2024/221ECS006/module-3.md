# Advanced Computer Networks (221ECS006) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the shift from distributed network control to programmable, virtualized networks. It explains SDN planes and OpenFlow, surveys common controllers, then treats NFV, its infrastructure and management, service chaining and telecom applications.

## SDN architecture and components
Software-Defined Networking separates the **control plane** (path decisions) from the **data plane** (packet forwarding) and exposes the network through a logically centralized controller.
- **Control plane:** the SDN controller computes paths and installs rules.
- **Data plane:** switches forward packets according to flow tables.
- **Application plane:** programs for traffic engineering, security or monitoring use northbound APIs (typically REST); the controller talks to switches through southbound interfaces such as OpenFlow.
**Exam tip:** Draw the three planes with northbound and southbound interfaces - a standard 9-mark diagram question.

## OpenFlow protocol
OpenFlow is the classic southbound protocol between controller and switch.
- Defines flow tables with match fields (headers, ingress port, VLAN), actions (forward, drop, modify), counters and priorities.
- Packets match the highest-priority entry; a table-miss entry may send the packet to the controller.
- The controller installs flows proactively or reactively (packet-in → decision → flow-mod).
**Exam tip:** Explain match-action tables and the packet-in/flow-mod exchange with a tiny example.

## SDN controllers: Ryu, OpenDaylight and ONOS
- **Ryu:** lightweight Python controller, popular for learning, research and prototyping.
- **OpenDaylight (ODL):** modular Java platform (Karaf) with many southbound plugins (OpenFlow, NETCONF, BGP), widely used in industry.
- **ONOS:** carrier-grade distributed Java controller aimed at high availability and performance for service providers.
**Exam tip:** Compare them by language, architecture (modular vs distributed) and intended use.

## SDN use cases
- **Traffic engineering:** global view enables dynamic path selection and load balancing.
- **Network virtualization and multi-tenancy:** overlays isolate tenants.
- **Security:** centralized ACLs, DDoS mitigation and anomaly detection.
- **Automation:** programmatic provisioning and policy enforcement.
**Exam tip:** Give one concrete example per use case instead of listing names only.

## NFV concepts
Network Function Virtualization decouples network functions (firewall, NAT, load balancer, DPI) from proprietary appliances and runs them as software VNFs on commodity servers.
- Motivation: lower capex/opex, faster service rollout, elasticity and vendor independence.
- A **VNF** is a virtualized network function; NFV complements SDN - NFV virtualizes functions, SDN programs connectivity between them.
**Exam tip:** Do not confuse SDN and NFV; state clearly that one separates control/forwarding and the other virtualizes functions.

## NFVI and MANO
- **NFVI (NFV Infrastructure):** hardware, virtualization layer (hypervisor) and virtual resources (compute, storage, network) on which VNFs run.
- **MANO (Management and Orchestration):** the **NFV Orchestrator** (end-to-end service lifecycle), **VNF Manager** (VNF lifecycle) and **VIM** (virtual infrastructure management, e.g., OpenStack).
**Exam tip:** Name the three MANO components with their roles - a very common 3-mark item.

## Service Function Chaining (SFC)
SFC steers traffic through an ordered sequence of service functions, for example firewall → NAT → intrusion detection.
- Classifiers identify flows; a service header (e.g., NSH) or overlay label records the chain position.
- Enables policy-driven ordering, elastic placement and reuse of functions across tenants.
**Exam tip:** Describe one chain with direction and the policy that selects it.

## NFV in telecom networks
- Applied in IMS, mobile cores (EPC/5G), SD-WAN, customer premises equipment and edge computing.
- Benefits: elastic scaling, rapid service creation, vendor independence; challenges: performance and latency, orchestration complexity and security of virtualized environments.
**Exam tip:** Present both benefits and challenges for a balanced answer.

## Quick self-check
1. **What interface lies between controller and switch?** The southbound interface, e.g., OpenFlow.
2. **What does the VIM do in MANO?** It manages the virtualized infrastructure resources (compute, storage, network).
3. **How do SDN and NFV differ?** SDN separates control from forwarding; NFV virtualizes network functions on commodity hardware.
