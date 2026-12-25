# Database Management Systems (ITT206) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from design to the relational model and its query languages. It covers relational algebra and calculus, SQL DDL and DML, views, assertions and triggers, the mapping of ER schemas to relations, and the integrity constraints a relational database enforces.

## Relational Algebra & Calculus
The relational model represents data as relations (tables) with tuples (rows) and attributes (columns); a relation schema has a name and attribute set, and a relation instance is a set of tuples.
- **Basic algebra:** selection (σ), projection (π), union (∪), set difference (−), Cartesian product (×), and renaming (ρ).
- **Derived operations:** intersection (∩), join (⋈), division (÷), outer joins.
- **Relational calculus:** tuple relational calculus (TRC) and domain relational calculus (DRC) are declarative - they state *what* to retrieve with predicates over tuples or domains.
Relational algebra is procedural and forms the basis of query optimisation; calculus underlies SQL semantics.

**Exam tip:** Be able to write a query in both algebra and TRC, and know that relational algebra is relationally complete with the five basic operations.

## SQL Data Definition Language (DDL)
DDL defines and changes schema objects:
- `CREATE TABLE Student(roll INT PRIMARY KEY, name VARCHAR(50) NOT NULL, dept VARCHAR(10));`
- `ALTER TABLE ... ADD / DROP / MODIFY` columns and constraints.
- `DROP TABLE ... [CASCADE | RESTRICT]`.
- `CREATE INDEX`, `CREATE SCHEMA`, `CREATE VIEW`.
Data types include numeric, character, date/time, boolean and large objects.

## SQL Data Manipulation Language (DML)
- **Query:** `SELECT dept, COUNT(*) FROM Student WHERE marks > 40 GROUP BY dept HAVING COUNT(*) > 5 ORDER BY dept;`
- **Update:** `INSERT`, `UPDATE`, `DELETE`.
- Clauses are evaluated logically as FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY.
- Joins may be inner, natural, left/right/full outer; nested queries use `IN`, `EXISTS`, `ANY`, `ALL`.

**Exam tip:** Explain the difference between `WHERE` and `HAVING` - `HAVING` filters groups after aggregation.

## Assertions, Triggers & Views
- **Assertion:** a schema-level boolean condition the database must always satisfy, e.g. `CREATE ASSERTION check_marks CHECK (NOT EXISTS (SELECT * FROM Student WHERE marks > 100));`
- **Trigger:** an event-condition-action rule fired on `INSERT`, `UPDATE` or `DELETE`, for row or statement granularity, before or after the event. `CREATE TRIGGER ... BEFORE INSERT ON ... FOR EACH ROW ...`
- **View:** a named, stored query - a virtual table. Views provide logical data independence and access control; updatable views are restricted, and `WITH CHECK OPTION` prevents rows that would vanish from the view.

## ER-to-Relational Mapping
1. Each **strong entity type** becomes a table with its simple attributes; the key is the entity key.
2. **Composite attributes** are flattened into their simple components.
3. Each **weak entity** becomes a table containing its partial key plus the owner's primary key (foreign key, with `ON DELETE CASCADE` if appropriate).
4. Each **1:1 relationship** is mapped by adding the key of one side to the other (prefer the side with total participation), or merged.
5. Each **1:N relationship** puts the key of the 1-side as a foreign key in the N-side table.
6. Each **M:N relationship** becomes a new table with both keys (as a composite key) plus relationship attributes.
7. **Multivalued attributes** become separate tables; **ISA hierarchies** use one table per class, per subclass, or a single table with a discriminator.

## Relational Database Constraints
- **Inherent:** no duplicate tuples; atomic attribute values.
- **Key constraints:** primary key unique and not null; candidate keys.
- **Entity integrity:** primary key cannot be NULL.
- **Referential integrity:** a foreign key value must match an existing tuple or be NULL.
- **Domain integrity:** data types, `CHECK`, `NOT NULL`, defaults.
- **Semantic/business constraints:** assertions, triggers.

## Structured Query Language (SQL) Basics
SQL combines DDL, DML, DCL and transaction control in one declarative language. It is set-based (duplicates are handled with `DISTINCT`/multisets), supports NULL three-valued logic (`TRUE`, `FALSE`, `UNKNOWN`), and is standardised, though dialects differ in details.

## Quick self-check
1. *Which relational algebra operations are primitive?* - Selection, projection, union, difference, Cartesian product (plus renaming).
2. *How is a M:N relationship mapped to tables?* - As a new table containing the keys of both entities (often as a composite primary key) plus any relationship attributes.
3. *What is the difference between a view and a trigger?* - A view is a virtual table defined by a query; a trigger is a procedural event-driven rule that runs automatically on data changes.
