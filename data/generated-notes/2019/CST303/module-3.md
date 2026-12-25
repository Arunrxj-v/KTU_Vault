# Computer Networks (CST303) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module is about the network layer's core job - moving packets from source to destination through a mesh of routers. It covers the design issues, the main routing algorithms (shortest path, flooding, distance vector, link state, multicast, mobile), congestion control, and the quality-of-service techniques that make networks usable for real-time traffic.

## Network Layer Design Issues
The network layer sits between the transport layer (end-to-end) and the data link (per-link). Key issues:
- **Store-and-forward packet switching:** each packet is buffered at every router before onward transmission.
- **Services to the transport layer:** connectionless (datagram, as in IP) or connection-oriented (virtual circuits).
- **Routing:** choosing the path for each packet.
- **Congestion control and QoS:** matching offered load to capacity and differentiating traffic.
- **Internetworking:** connecting heterogeneous networks (different addressing, MTUs, technologies).

## The Optimality Principle
If router J lies on the optimal path from I to K, then the paths I→J and J→K are also optimal. Consequence: the optimal routes from all sources to a destination form a **sink tree** rooted at the destination - every router needs only its next hop toward each destination. This justifies per-destination routing tables and shortest-path algorithms.

## Shortest Path Routing
Model the network as a graph with link weights (hop count, delay, inverse bandwidth). Run Dijkstra's algorithm from the source:
- Repeat: add the unvisited node with the smallest tentative distance; relax its neighbours.
- Complexity O(V²) straightforward, O(E + V log V) with a heap.
- Link weights can be administratively tuned to spread load (OSPF does this).

## Flooding
Every incoming packet is sent out on every line except the one it arrived on.
- Explosion control: sequence numbers per source, hop counters, or spanning-tree forwarding.
- Uses: broadcasting, robustness (a path always exists), benchmarking (flooding finds the shortest delay), and route discovery in some protocols (e.g. early ARPANET).
- Drawback: massive duplicate traffic.

## Distance Vector Routing
Each router keeps a table (destination, best distance, next hop) and shares it with **direct neighbours** periodically.
- On receiving a neighbour's table, update: for each destination, if cost_to_neighbour + neighbour_distance < own distance, replace.
- Based on Bellman-Ford: d(x, y) = min over neighbours v of {c(x,v) + d(v, y)}.
- **Count-to-infinity problem:** a broken link propagates good news slowly - fixes include split horizon, poisoned reverse or a finite "infinity".
- Example: RIP.

**Exam tip:** Work a small table update by hand and demonstrate the count-to-infinity failure.

## Link State Routing
Every router learns the complete topology, then computes shortest paths locally:
1. Discover neighbours (HELLO packets).
2. Measure cost to each.
3. Construct a link-state packet.
4. Flood it reliably to all routers (sequence numbers prevent old copies).
5. Run Dijkstra on the accumulated graph.

Advantages over DV: fast convergence, no count-to-infinity, each router has a full map. Cost: flooding overhead and memory for the topology database. Example: OSPF, IS-IS.

## Multicast Routing
One packet delivered to a group of receivers. The route set forms a tree spanning sources and members:
- **DVMRP:** reverse-path forwarding with pruning - forward away from the source unless the packet arrived on the source path.
- **MOSPF:** link-state with group membership.
- **Core-based trees / shared trees:** members join a central rendezvous point.
- Saves bandwidth compared to unicast per receiver.

## Routing for Mobile Hosts
A host moves between networks, so its fixed IP address no longer matches its location.
- **Home agent** and **foreign agent** (Mobile IP): the home agent intercepts packets for the mobile node and tunnels them to its care-of address.
- **Triangle routing** is the direct consequence; route optimisation can shorten it.
- Mobile ad hoc networks (MANETs) use reactive (AODV) or proactive (OLSR) discovery.

## Congestion Control Algorithms
Congestion occurs when offered load approaches capacity - queues grow, delay explodes, throughput can collapse.
- **Open loop (prevention):** retransmission policy, window policy, admission control, traffic shaping (leaky bucket, token bucket).
- **Closed loop (removal):** congestion detection (queue length, dropped packets, delay), feedback (choke packets, ECN, ICMP source quench - deprecated), and remedies (rate reduction, load shedding).
- Router policy: queueing disciplines such as FIFO, priority, fair queueing and RED.

## Quality of Service (QoS)
Requirements for multimedia: bounded delay, bounded jitter, guaranteed bandwidth, low loss.
Techniques:
- **Leaky bucket / token bucket** shaping.
- **Admission control** and resource reservation (RSVP).
- **Scheduling:** priority queueing, weighted fair queueing, round-robin.
- **Differentiated services** (class marking at the edge, simple treatment in the core).
- **Integrated services** (per-flow reservation).
- Overprovisioning and traffic engineering remain practical options.

## Quick self-check
1. **What is the sink tree?** - The union of optimal routes from all sources to one destination - the basis of per-destination routing tables.
2. **Why does distance vector suffer count-to-infinity?** - Bad news travels one hop at a time, so distances creep up toward "infinity".
3. **Which algorithm does link-state routing run?** - Dijkstra's shortest-path algorithm on the flooded topology database.
