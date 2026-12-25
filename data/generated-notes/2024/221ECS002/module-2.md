# Cloud Computing (221ECS002) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module looks under the hood of the cloud: the datacenter architecture and the virtualization technologies that make multi-tenant resource pooling possible, from hypervisors to software-defined networks.

## Datacenter architecture
A cloud datacenter is a warehouse-scale computer.

- Rows of racks hold servers, storage arrays and network switches.
- Power distribution (UPS, PDU), cooling and physical security dominate operating cost; PUE (power usage effectiveness) measures efficiency: PUE = total facility power / IT power.
- Resources are organised by regions and availability zones for fault isolation and latency.
- Redundancy (N+1), replication and automated failover provide resilience.

## Virtualization
Virtualization abstracts physical resources into logical ones, enabling consolidation and isolation.

- **Hypervisor** (virtual machine monitor): software that runs and isolates virtual machines. Type 1 (bare-metal: Xen, KVM, VMware ESXi) runs directly on hardware; Type 2 (hosted: VirtualBox) runs on an OS.
- A **VM** has virtual CPU, memory, disk and NIC, with its own guest OS.
- **Hardware-assisted** virtualization uses CPU extensions (Intel VT-x, AMD-V) for efficient traps.
- Benefits: consolidation, isolation, snapshots, migration (live migration), rapid provisioning. Costs: overhead and the extra guest OS.

**Exam tip:** Draw the layers: hardware -> hypervisor -> VMs -> guest OS -> app, and contrast with containers.

## Resource management and scheduling
- The provider must decide **placement** of VMs on hosts, considering CPU, memory, network, energy and SLA.
- Bin packing heuristics reduce fragmentation; live migration balances load and enables maintenance.
- Overcommitment increases utilisation but risks noisy neighbours and SLA violations.
- Metering and quotas implement the measured-service characteristic.

## Software-defined infrastructure
- **Software-defined networking (SDN):** separates the control plane from the data plane; a controller programs switches via OpenFlow or APIs.
- **Software-defined storage (SDS):** pools heterogeneous disks with policies for replication, tiering and snapshots.
- **NFV:** network functions (firewall, load balancer) run as software.
- Overlay networks (VXLAN) and virtual switches connect tenant networks securely.

**Exam tip:** Explain the SDN control/data plane split with a simple diagram - controller in the middle, switches below, applications above.

## Quick self-check
1. Difference between Type 1 and Type 2 hypervisors? - Type 1 runs directly on hardware; Type 2 runs on a host OS.
2. What is live migration? - Moving a running VM between hosts with negligible downtime.
3. What does SDN separate? - The control plane (decision) from the data plane (forwarding).
