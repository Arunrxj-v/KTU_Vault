# Database Management Systems Lab (CSL333) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This first lab unit covers the path from a problem statement to a working database: drawing an ER diagram, creating and configuring the database, defining tables with constraints and indexes, and loading initial data. These are the DDL and setup skills every later SQL exercise depends on.

## ER modelling and schema design
Read the problem description, list the **entities** (nouns), their **attributes** (properties), and the **relationships** (verbs) between them. Decide cardinality (1:1, 1:N, M:N) and participation (total or partial). A many-to-many relationship becomes a junction table in the relational schema.

Key points:
- Every entity needs a key attribute.
- Weak entities depend on an owner entity and use a composite key.
- Normalize at least to 3NF to avoid redundancy anomalies.

**Exam tip:** State cardinality and participation explicitly on the ER diagram; a correct diagram before coding saves debugging.

Example: a Library schema could have `Member`, `Book`, `Loan`, with `Loan` as an M:N bridge carrying `loan_date` and `due_date`.

## Creating, modifying and deleting databases
Using a UI (e.g. phpMyAdmin or pgAdmin) or SQL:
```sql
CREATE DATABASE library;
SHOW DATABASES;          -- MySQL
USE library;
ALTER DATABASE library CHARACTER SET utf8mb4;
DROP DATABASE library;   -- destructive!
```
Configuration includes character set/collation, user ownership, and access settings. Deletion is irreversible in most systems, so always confirm before dropping.

**Exam tip:** Know the difference between `DROP DATABASE` (removes everything) and `DELETE FROM` (removes rows only).

## DDL: tables, constraints, relationships, indexes
DDL defines structure:
```sql
CREATE TABLE Member (
  member_id INT PRIMARY KEY,
  name      VARCHAR(80) NOT NULL,
  email     VARCHAR(120) UNIQUE,
  joined_on DATE DEFAULT CURRENT_DATE
);

CREATE TABLE Loan (
  loan_id   INT PRIMARY KEY,
  member_id INT NOT NULL,
  book_id   INT NOT NULL,
  due_date  DATE,
  FOREIGN KEY (member_id) REFERENCES Member(member_id)
    ON DELETE CASCADE
);

ALTER TABLE Member ADD phone VARCHAR(15);
CREATE INDEX idx_loan_member ON Loan(member_id);
```
Constraint types: `PRIMARY KEY`, `FOREIGN KEY`, `UNIQUE`, `NOT NULL`, `CHECK`, `DEFAULT`. Indexes speed up lookups and joins but cost space and slow down inserts.

**Exam tip:** Foreign keys enforce referential integrity; `ON DELETE CASCADE` vs `RESTRICT` is a common viva question.

## Data initialization: insert and import
```sql
INSERT INTO Member (member_id, name, email)
VALUES (1, 'Asha', 'asha@example.com');

INSERT INTO Member (member_id, name) VALUES (2, 'Ravi', 'ravi@example.com');
```
Bulk import can use `LOAD DATA INFILE` (MySQL), `COPY` (PostgreSQL), or a UI import wizard for CSV files. Before importing, match column order and data types, handle NULLs, and wrap the load in a transaction where supported so a bad file can be rolled back.

## Quick self-check
1. Which constraint prevents duplicate emails?
   - `UNIQUE` (on the email column).
2. What does a foreign key reference?
   - The primary (or unique) key of another table.
3. Which command removes a table's structure and data?
   - `DROP TABLE` (unlike `DELETE`, which removes rows only).
