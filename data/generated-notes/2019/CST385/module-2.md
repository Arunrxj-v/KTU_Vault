# Client Server Systems (CST385) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module classifies client/server systems by the number of participants and by their tier structure. It explains two-tier and three-tier computing, the role of middleware and the Model-View-Controller pattern, and surveys topologies and architectures used for business information systems.

## Client/Server Types
- **Single client / single server:** one client talks to one server - the simplest case, used in small applications and testing.
- **Multiple clients / single server:** many clients share one server (file, print, database); the server must handle concurrency, queuing and fairness.
- **Multiple clients / multiple servers:** clients are distributed among servers, often with a directory or load balancer deciding which server handles a request; this improves capacity and fault tolerance.
- **Integration with distributed computing:** client/server is extended across heterogeneous machines, protocols and administrative domains, requiring naming, security and transaction coordination.
- **Alternatives to client/server:** mainframe/terminal systems, peer-to-peer networks, and web-based (browser/server) computing.

**Exam tip:** For a "compare types" question, sketch each arrangement and state its scalability and failure behavior.

## Classification of Client/Server Systems
- Classification can be by function (file, database, application, web), by tier (two-tier, three-tier, n-tier), or by coupling (tight versus loose).
- Two-tier keeps presentation on the client and data on the server; business logic usually lives in the client or in stored procedures.
- Three-tier inserts a middle layer for business logic, improving scalability and security.
- N-tier generalizes this to separate web, application, domain and data layers.

## Two-Tier Computing
- Client contains the user interface and often the business logic; server hosts the database.
- Advantages: simple design, fast development for small systems, good performance on a LAN with few users.
- Disadvantages: "fat" clients are hard to deploy and update; business rules duplicated across clients; poor scalability as users grow; database connections are consumed by every client.

## Middleware
- Middleware is software between client and server that hides heterogeneity and provides common services.
- Categories: remote procedure calls (RPC), message-oriented middleware, transaction monitors (TP monitors), object request brokers, and database connectivity drivers.
- Functions: location transparency, marshalling, security, queuing, connection pooling, and transaction management.
- Middleware makes three-tier and distributed applications practical.

## Three-Tier Computing and MVC
- Tiers: presentation (client), application/business logic (middle server), data (database server).
- Benefits: thinner clients, centralized business rules, better security (database not exposed), connection pooling, and easier scaling.
- **Model-View-Controller** organizes the presentation tier: the *Model* holds data and rules, the *View* renders it, the *Controller* handles input and updates the model. It separates concerns and allows multiple views of one model.

## Principles behind Client/Server Systems
- Service orientation: clients request, servers provide.
- Location transparency: clients need not know where a service runs.
- Shared resources: data and devices are centralized where appropriate.
- Scalability through distribution, modularity, and standardized protocols.
- Asymmetry of roles: servers are long-running and trusted; clients are many and less trusted.
- Concurrency and fault isolation: one slow client should not block others.

## Client/Server Topologies
- **Bus/LAN:** clients and servers share a broadcast medium.
- **Star:** all nodes connect to a central hub/switch - dominant in modern LANs.
- **Ring:** data travels in a loop.
- **Hierarchical/tree:** departmental servers connect to enterprise servers.
- Physical topology is distinct from logical client/server roles; a server can be reached across any topology.

## Existing Architectures and Business Information Systems
- Common architectures: file-sharing, database server, transaction processing, web application, and service-oriented (microservices).
- A business information system typically combines a presentation layer (web or desktop), an application layer (ERP/CRM logic), and a database layer, plus integration and reporting.
- Choice depends on user count, security, transaction needs, existing infrastructure, and budget.

## Quick self-check
1. Why does two-tier computing scale poorly? - Business logic is duplicated on fat clients and every client holds a database connection.
2. What does middleware hide? - Heterogeneity of hardware, operating systems, languages and locations, while adding common services.
3. What are the three parts of MVC? - Model, View, Controller.
