# Advanced Database Management (221TCS001) - Module 1
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
Database-system concepts, the relational data model and the SQL interface that the later modules build upon.
## Database system architecture
A DBMS sits between users and physical files. The three-level architecture is internal (physical), conceptual (logical) and external (views).
- **Logical data independence:** change the conceptual schema without changing views or applications.
- **Physical data independence:** change storage structures without changing the conceptual schema.
Roles include the DBA, application programmers and end users; the main components are the query processor, storage manager and transaction manager.
## Data models and ER design
The entity-relationship model uses entities, attributes (key, composite, multivalued, derived) and relationships with cardinality (1:1, 1:N, M:N) and participation constraints; weak entities depend on a strong owner. Map to tables with foreign keys, and resolve M:N relationships with a junction table that can carry its own attributes.
## Relational model and algebra
A relation is a set of tuples over a schema with domains. Keys are superkey, candidate, primary and foreign. Core algebra operators: selection (sigma), projection (pi), union, set difference, Cartesian product, join (theta, natural, outer) and division.
SQL is declarative; a query is logically evaluated as FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY. Integrity constraints include domain, entity, referential and CHECK constraints, supplemented by triggers and assertions.
**Exam tip:** Be able to write both a relational algebra expression and the equivalent SQL for a multi-table query involving aggregation, and use NOT EXISTS to express division ("students who took all courses").
## SQL facilities
Joins, scalar and correlated subqueries, aggregates, window functions, views, indexes, DDL/DML/DCL, stored procedures, and transactions with COMMIT and ROLLBACK.
## Mapping an ER schema to tables
1. Strong entity -> table with its key attributes.
2. Weak entity -> table including the owner's primary key, with a composite key.
3. 1:N relationship -> foreign key on the N side (or merge into one table if participation is total).
4. M:N relationship -> separate table with both keys plus relationship attributes.
5. Multivalued attribute -> separate table; composite attribute -> flatten into columns.
6. Choose a primary key for each table and add referential constraints.

## Quick self-check
1. Define physical data independence. - The ability to change the physical schema without altering the conceptual schema or applications.
2. Why resolve an M:N relationship into a separate table? - It cannot be represented by a single foreign key, and the relationship may have its own attributes.
3. Difference between WHERE and HAVING? - WHERE filters rows before grouping; HAVING filters groups after aggregation.
