# Data Science Privacy & Ethics (PEADT412) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Data lives in databases, and databases are where much privacy and security failure happens. This module covers relational databases and their features, metadata and its management, common security challenges, and practical prevention methods from access control to backups.

## Relational databases
A relational database stores data in relations (tables) of rows (tuples) and columns (attributes), with the schema defining structure and constraints. Key ideas:
- **Primary key** uniquely identifies a row; a **foreign key** references another table's primary key, enforcing referential integrity.
- **SQL** is the query language: SELECT, INSERT, UPDATE, DELETE, plus joins and aggregates.
- **ACID properties:** atomicity (all or nothing), consistency (constraints preserved), isolation (concurrent transactions do not interfere), durability (committed data survives failure).
- **Normalisation** (1NF, 2NF, 3NF) removes redundancy that causes update anomalies.

## Database features
Modern systems add views (virtual tables for controlled access), indexes (fast lookup), stored procedures, triggers, transactions with rollback, users and roles with privileges, replication and backup utilities. These features support both performance and governance.

## Metadata
Metadata is data about data - it describes the meaning, structure, origin and usage of stored data.
- **Descriptive metadata** documents content: table and column names, definitions, units, owner, source, sensitivity classification.
- **Structural metadata** describes organisation: schemas, tables, relationships, types, keys and indexes.
- **Schemas** define the logical structure of the database (star, snowflake and normalised schemas in analytics).
- **Metadata management** maintains a data catalog, lineage (where data came from and went), business glossary, and access policies - essential for privacy work, since you cannot protect data you cannot locate.

## Common security challenges
- **Human error** - misconfigured permissions, accidental exposure, weak passwords, falling for phishing. Often the largest cause of incidents.
- **SQL injection** - untrusted input is concatenated into a query, letting an attacker read, alter or delete data (e.g. `' OR 1=1 --`). Prevent with parameterised queries/prepared statements, input validation, least-privilege accounts and escaping.
- **DDoS (Distributed Denial of Service)** - many compromised hosts flood the service so legitimate users are denied access. Prevent with rate limiting, traffic filtering, load balancing and upstream provider protection.
- **Malware attacks** - ransomware, trojans and spyware encrypt or exfiltrate data. Prevent with patching, antivirus/EDR, email hygiene and least privilege.

## Prevention methods
- **Access control** - role-based or attribute-based permissions, least privilege, strong authorisation (GRANT/REVOKE, views, row-level security).
- **Auditing** - logging who accessed what and when, with review and alerts; supports detection and accountability.
- **Authentication** - verify identity with strong passwords, multi-factor authentication and certificate/session management.
- **Encryption** - at rest (disk/column encryption with key management) and in transit (TLS); hashing (never reversible) for passwords with salting.
- **Integrity controls** - constraints, checksums, digital signatures, versioning to detect tampering.
- **Backups** - regular, tested, off-site and immutable (3-2-1 rule) copies enable recovery from ransomware and hardware failure.

```sql
-- parameterised query (safe)
SELECT * FROM Users WHERE email = ? AND password_hash = ?;
-- never build: "... WHERE email = '" + input + "'"
```

**Exam tip:** For each attack, give the mechanism, one example, and the matching countermeasure - that structure earns full marks.

## Quick self-check
1. What does ACID stand for? - Atomicity, consistency, isolation, durability.
2. Best defence against SQL injection? - Parameterised queries with least-privilege database accounts.
3. Difference between descriptive and structural metadata? - Descriptive explains meaning/content; structural describes organisation and schema.
