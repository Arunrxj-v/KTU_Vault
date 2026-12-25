# Introduction To Mobile Computing (CST415) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Mobile data management deals with storing, replicating, and querying data on devices that disconnect. It covers caching, synchronisation, transaction models, context awareness, and middleware.

## Mobile databases and replication
A mobile database runs partly on the device and synchronises with a server.

- **Hoarding / caching:** keep likely-needed data locally while connected.
- **Replication:** copies of data exist at multiple sites; conflicts must be resolved when updates diverge.
- **Synchronisation:** exchange changes at reconnection, by push, pull, or both.

## Transaction models
Traditional ACID transactions are difficult on mobile devices because of disconnections, battery limits, and scarce resources.

- **Mobile transactions** relax strict atomicity or allow disconnected operation followed by reconciliation.
- **Two-tier vs three-tier:** direct client-server, or client through a middleware server.
- **Compensation:** committed effects may be undone later if a global transaction fails.

**Exam tip:** Compare ACID with the relaxed mobile model and name disconnection as the reason for relaxation.

## Data caching and consistency
- Cache invalidation may be server-driven or client-driven.
- Weak consistency is often acceptable for mobile apps; strong consistency costs bandwidth and latency.

## Context-aware computing
Context is any information describing the situation: location, time, user activity, device state, network quality.

Applications adapt to context: navigation follows location, a phone dims in darkness, and messaging defers large downloads on metered links.

Challenges include sensing accuracy, privacy, heterogeneity, and the energy cost of sensing.

## Mobile middleware
Middleware hides heterogeneity and handles communication, discovery, adaptation, and security.

Examples include platform APIs (Android, iOS), message-oriented middleware, cloud synchronisation frameworks, and REST-based services.

## Data management challenges
- **Disconnection:** applications must decide what to cache and how to reconcile on reconnect.
- **Heterogeneity:** devices, storage engines, and schemas differ and must interoperate.
- **Limited resources:** storage, memory, and battery restrict how much data is kept locally.
- **Consistency trade-offs:** partition-tolerant choices arise because disconnection is normal, not exceptional.

A common architecture is an offline-first client with a local database, a sync engine, and a server-side source of truth.

## Quick self-check
1. Why are strict ACID transactions difficult on mobile devices? - Disconnections and resource limits make atomicity and availability hard to guarantee.
2. What is hoarding? - Pre-loading data on the device while connected so it is available while disconnected.
3. Give two examples of context. - Location and network quality.
