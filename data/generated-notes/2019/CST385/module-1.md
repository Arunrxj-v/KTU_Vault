# Client Server Systems (CST385) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the client/server computing model and the forces that drove its adoption. It surveys the main server roles, the fat/thin and stateless/stateful distinctions, the relationship with mainframes, and the business and technology motivations behind distributed systems.

## The Basic Client/Server Computing Model
- A **client** requests services; a **server** provides them, usually over a network.
- The relationship is cooperative: the client initiates, the server listens and responds, and both may process data.
- Separation of concerns lets clients focus on presentation/interaction and servers on data, security and shared resources.
- A server may itself be a client of another server (for example, a web server querying a database), forming multi-level systems.

## Servers for Every Client
- **File server:** stores and shares files; the client does the processing.
- **Print server:** queues print jobs and manages printers.
- **Application server:** hosts business logic and runs application components.
- **Mail server:** stores, sends and receives mail (SMTP, IMAP/POP).
- **Directory services server:** stores identity and resource information (LDAP, Active Directory).
- **Web server:** serves HTTP content and applications (Apache, Nginx).
- **Database server:** owns the data and answers queries (SQL).
- **Transaction server:** manages atomic request-response operations such as banking transfers.

## Fat or Thin Clients
- A **fat (thick) client** performs much of the processing locally and uses the server mainly for storage or data; rich desktop applications are typical.
- A **thin client** relies on the server for processing and only handles display and input; a browser or remote desktop is typical.
- Trade-offs: fat clients use local resources and work with less network traffic, but are harder to update and secure; thin clients centralize management, at the cost of server load and dependence on the network.
- Modern practice often sits in between (rich web clients).

## Stateless or Stateful
- A **stateless** server keeps no memory of previous requests; each request carries all needed context. HTTP is inherently stateless, which scales easily.
- A **stateful** server remembers sessions (shopping cart, database connection), requiring session storage or sticky routing.
- Cookies, tokens and hidden fields add state to stateless protocols.

## Servers and Mainframes
- The **mainframe-centric model** placed all processing and storage on a central machine accessed by dumb terminals.
- Client/server moved processing to PCs while keeping data centralized, offering lower cost, better usability and gradual scaling.
- Mainframes remain strong for very high transaction volumes, availability and batch work; the modern pattern is hybrid, with mainframes as data servers to networked clients.

## Client/Server Functions
- Presentation (user interface), application logic (business rules), and data management are the classic three functions.
- These can be split across tiers: two-tier puts presentation on the client and data on the server; three-tier inserts a middle application server.

## Driving Forces - Business Perspective
- Need for faster decision-making and local control of information.
- Cost savings from cheaper PCs and LANs versus centralized hardware.
- Flexibility to adapt to changing business processes, and improved user productivity.
- Competitive pressure toward distributed, responsive systems, while still requiring centralized corporate data.

## Driving Forces - Technology Perspective
- Declining cost and rising power of PCs and workstations.
- High-speed local area networks and standardized protocols (TCP/IP).
- Relational databases, fourth-generation languages, and graphical user interfaces.
- Object-oriented development, middleware, and internet/web technologies.

## Quick self-check
1. Give one advantage and one disadvantage of a thin client. - Centralized management, but heavy server/network dependence.
2. What does stateless mean for a server? - It does not retain information between requests; each request is self-contained.
3. How did client/server change the mainframe model? - It moved processing and interfaces to PCs while keeping shared data on servers.
