# Client Server Systems (CST385) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module examines what the client and the server each do in a client/server application. It covers client services, RPC and remote services, server functionality and network operating systems, then turns to organizational expectations, performance improvement and the advantages of downsizing.

## Client Services
- The client handles presentation, user interaction, local caching, input validation and request formatting.
- **Request for services:** the client locates the service, sends a request (often in a standardized protocol), waits for a response, and handles errors or retries.
- Clients may keep a local cache to reduce network traffic, but must then handle consistency and invalidation.
- Security on the client includes authentication of the user, protection of credentials, and sandboxing untrusted content.

## RPC and Remote Services
- **Remote Procedure Call** lets a program call a procedure on another machine as if it were local: the client stub marshals arguments, the server stub unmarshals them, invokes the procedure, and returns the result.
- RPC hides the network, but introduces partial failure, latency, and idempotency concerns.
- **Windows services** are long-running background processes managed by the service control manager; they can start before login and run without a desktop.
- **Print services** accept, queue, spool, and schedule jobs across shared printers with access control.
- **Remote boot services** (PXE, DHCP/TFTP) let diskless clients download an image and start over the network.
- Other remote services include remote file access (SMB/NFS), directory services, and terminal services.
- **Utility services** provide time synchronization, logging, backup, DNS, and monitoring.

## Server Functionality
- A server listens for requests, authenticates them, executes the work, and returns responses - while managing many concurrent connections.
- Core duties: process and thread management, connection pooling, queuing and prioritization, access control, logging and auditing, and graceful degradation.
- Servers are designed for availability: redundancy, clustering, failover, and health checks.

## Network Operating System and Platforms
- A **network operating system (NOS)** provides file/print sharing, user and group management, authentication, and network services on top of a host OS - examples: Windows Server, Linux/UNIX, Novell NetWare historically.
- Available server platforms span commodity x86 servers, ARM servers, mainframes, and cloud instances.
- Server operating systems are tuned for throughput, many connections, long uptime, and remote administration rather than desktop interaction.

## Organizational Expectations
- Reliability and availability for business-critical services.
- Security and regulatory compliance.
- Scalability as users and data grow.
- Manageability: centralized configuration, updates, backup, and monitoring.
- Cost-effectiveness and a clear return on investment.
- Support for mobile and remote users.

## Improving Performance
- Reduce round trips: batch requests, use caching, and avoid chatty interfaces.
- Optimize the database: indexes, query tuning, connection pooling, and stored procedures where appropriate.
- Balance load: distribute clients over multiple servers; partition data or functions.
- Improve the network: bandwidth, latency, compression, and efficient protocols.
- Profile before optimizing; tune the bottleneck rather than every component.

## Single System Image
- A single system image presents a cluster or distributed set of machines as one coherent system to users and administrators: one login, one namespace, one management view.
- Benefits: simpler administration, transparent failover, and easier scaling.
- Costs: complex consistency, shared state, and synchronization.

## Downsizing and Rightsizing
- **Downsizing** moves applications from mainframes or midrange systems to smaller, cheaper servers and PCs.
- **Rightsizing** chooses the platform that best fits the workload rather than blindly shrinking - a mainframe may still be right for huge transaction volumes.
- Motivations: cost, flexibility, vendor independence, and user empowerment; risks: immature tools, integration pain, and hidden operational costs.

## Advantages and Disadvantages
- **Advantages:** better user interface, local processing, incremental scaling, lower entry cost, flexibility, and data sharing.
- **Disadvantages:** complexity of distributed management, security exposure, network dependence, backup and consistency challenges, and higher support burden.

## Applications
- Enterprise resource planning, banking and ATMs, airline reservation, e-governance, e-commerce, web services, and cloud applications.

## Quick self-check
1. What does an RPC client stub do? - It marshals arguments and sends the request, hiding network details from the caller.
2. Why is connection pooling useful? - It reuses database connections instead of paying setup cost for every client request.
3. Distinguish downsizing from rightsizing. - Downsizing means moving to smaller platforms; rightsizing means matching the platform to the workload.
