# Database Management Systems (ITT206) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module lays the conceptual foundation of database systems: the three-schema architecture and data independence, client/server deployment of a DBMS, and the entity-relationship model used for database design. It develops ER notation for structural constraints, weak entities and complex designs, then closes with basic DBMS concepts and languages.

## Three-Schema Architecture & Data Independence
The ANSI/SPARC architecture separates a database into three levels:
- **Internal (physical) schema:** how data is stored - files, indexes, access paths.
- **Conceptual (logical) schema:** the community view - entity types, relationships and constraints for the whole database.
- **External schema (views):** individual user views, possibly derived from the conceptual schema.

**Data independence** is the capacity to change one level without altering the next:
- **Physical data independence:** change storage structures or devices without changing the conceptual schema.
- **Logical data independence:** change the conceptual schema (e.g., add a relation) without changing external views or programs.

**Exam tip:** Draw the three levels with the two mappings (external/conceptual and conceptual/internal) - a standard part-A question.

## Client/Server Architectures for DBMS
- **Two-tier:** client applications talk directly to the database server; simple, but exposes SQL and scales poorly.
- **Three-tier:** client - application server (business logic) - database server; better security, scalability and maintainability; typical for web applications.
- **Distributed / N-tier:** replication, partitioning and middleware spread load and improve availability.

The DBMS server handles storage, concurrency, recovery and query optimisation; clients send requests over a network protocol and receive result sets.

## Entity-Relationship (ER) Model Basics
The ER model represents a mini-world with **entities** (objects with independent existence), **attributes** (properties) and **relationships** (associations).
- Attribute kinds: simple, composite, multivalued, derived.
- Notation: rectangles for entity types, diamonds for relationships, ellipses for attributes; key attributes underlined.
- An entity set groups entities of the same type; a relationship set groups relationship instances.

## Structural Constraints (Roles & Cardinality)
- **Cardinality ratio:** 1:1, 1:N or M:N for binary relationships.
- **Participation:** total (every entity must participate) or partial, often written as (min, max), e.g., (0, N).
- **Role names:** needed when one entity set participates twice in a relationship, such as employee-manages-employee.
Constraints come from mini-world rules, not from the current data.

## Weak Entity Types & Identifying Relationships
A **weak entity** has no key of its own. It is identified by its **partial key** together with the key of an **owner (identifying) entity** via an identifying relationship.
- Drawn with a double rectangle; identifying relationship a double diamond; partial key dashed-underline.
- Participation in the identifying relationship is total, and the weak entity is existence-dependent.
- Example: `DEPENDENT` of `EMPLOYEE` - dependents are identified only through their employee.

## Refining ER Design for Complex Databases
- Decide whether a concept is an entity or an attribute (a multivalued attribute may become a weak entity).
- Avoid redundancy: a relationship that can be derived from others should be removed.
- Use specialization/generalization (ISA hierarchies) for overlapping or disjoint subclasses.
- Watch for fan traps and chasm traps - relationships that lose meaning when joined naively.
- Keep the model faithful to the requirements, not to the current implementation.

## Database System Concepts & Languages
- **DDL** (Data Definition Language): defines schemas - `CREATE`, `ALTER`, `DROP`.
- **DML** (Data Manipulation Language): queries and updates - `SELECT`, `INSERT`, `UPDATE`, `DELETE`; may be procedural or declarative (SQL is declarative).
- **DCL**: authorisation - `GRANT`, `REVOKE`.
- **TCL**: transaction control - `COMMIT`, `ROLLBACK`.
- A DBMS also provides security, integrity enforcement, concurrency control and recovery.

## Quick self-check
1. *What is logical data independence?* - The ability to change the conceptual schema without changing external schemas or application programs.
2. *How is a weak entity identified?* - By its partial key combined with the key of its owner entity through an identifying relationship.
3. *What does (min, max) notation capture?* - The minimum and maximum number of relationship instances an entity can participate in - participation and cardinality together.
