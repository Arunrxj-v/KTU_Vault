# Cloud Computing (CST423) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module explains virtualisation, the technology that lets one physical machine host many isolated execution environments, and relates it to grid and cloud computing. It then covers data storage and how storage becomes a cloud service spanning LANs to WANs.

## Virtualisation foundations
Virtualisation abstracts physical resources into logical ones. A **hypervisor** (virtual machine monitor) creates and manages virtual machines (VMs), each with its own virtual CPU, memory, disk and network.
- **Type 1 (bare-metal):** runs directly on hardware (e.g. Xen, KVM, VMware ESXi); better performance.
- **Type 2 (hosted):** runs on an operating system (e.g. VirtualBox); easier but slower.
- Key mechanisms: CPU virtualisation (privileged instructions trapped and emulated), memory virtualisation (shadow page tables or hardware-assisted EPT/NPT), and I/O virtualisation (emulated or paravirtualised devices).
- **Containers** virtualise at the OS level: they share the host kernel and isolate processes, giving lower overhead than VMs. VMs isolate more strongly.
- Benefits: consolidation, isolation, snapshots, live migration, and rapid provisioning.

## Grid, cloud and virtualisation
- **Grid computing** joins geographically distributed, often heterogeneous, resources from multiple organisations to solve large problems (e.g. scientific workloads). It emphasises resource sharing across administrative domains, often with batch-style job submission.
- **Cloud computing** offers elastic, on-demand, self-service resources with metered billing, usually within a provider's data centres.
- **Virtualisation and cloud computing:** virtualisation is the enabling technology, not the cloud itself. The cloud adds self-service, elasticity, metering, and a service interface on top of virtualised resources. A VM can be cloned or migrated in minutes, which is what makes elasticity practical.
- Differences: grid is typically job-oriented and federated; cloud is service-oriented and commercially provisioned. Both share resource pooling and distributed execution.

**Exam tip:** A common question asks "is virtualisation the same as cloud?" Answer: virtualisation is one enabling technology; cloud adds self-service, elasticity and metering.

## Data storage and cloud storage
- **Data storage** in a cloud must be scalable, durable and accessible: block storage (volumes attached to VMs), file storage (shared directories), and object storage (buckets with keys, metadata and HTTP access).
- **Cloud storage** is a service model where data is stored on remote servers and accessed over a network: examples include object stores, managed databases, and backup/archive services.
- Key properties: durability (replication or erasure coding), availability, consistency, and elasticity. Data is replicated across machines or data centres for fault tolerance.
- **Cloud storage from LANs to WANs:** storage starts on a local-area network (NAS/SAN inside a data centre) and is extended over wide-area networks to remote data centres and end users. WAN access introduces latency, bandwidth limits and security concerns, so caching, compression, and encryption are used. A storage area network (SAN) provides block access, network-attached storage (NAS) provides file access, and object storage provides a WAN-friendly HTTP API.

**Exam tip:** Compare block, file and object storage: attachment model, typical protocol, and best use case.

## Quick self-check
1. **What is a hypervisor?** A layer that creates and manages virtual machines on physical hardware.
2. **How does a container differ from a VM?** A container shares the host kernel and isolates processes; a VM runs a full guest OS on virtual hardware.
3. **Why is WAN storage harder than LAN storage?** Higher latency, limited bandwidth and untrusted networks require caching, compression and encryption.
