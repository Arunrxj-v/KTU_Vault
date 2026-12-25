# Database Management Systems Lab (CSL333) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This unit covers the control side of SQL: transactions (making changes atomic and reversible), privileges (controlling who may do what), and views and assertions (controlling what data users see and what states the database allows). These features are what make a database reliable and secure rather than merely queryable.

## TCL: transaction control
A transaction is a unit of work that either completes entirely or not at all (ACID: atomicity, consistency, isolation, durability).
```sql
START TRANSACTION;           -- or implicit with autocommit off
UPDATE Account SET balance = balance - 500 WHERE id = 1;
UPDATE Account SET balance = balance + 500 WHERE id = 2;
COMMIT;                      -- make changes permanent

START TRANSACTION;
DELETE FROM Loan WHERE loan_id = 7;
ROLLBACK;                    -- undo everything since start

START TRANSACTION;
INSERT INTO Audit(msg) VALUES ('step 1');
SAVEPOINT sp1;
INSERT INTO Audit(msg) VALUES ('step 2');
ROLLBACK TO sp1;             -- keep step 1, undo step 2
COMMIT;
```
- `COMMIT` - persist the transaction.
- `ROLLBACK` - undo to the start (or to a savepoint).
- `SAVEPOINT` - a named point within the transaction.

**Exam tip:** A `COMMIT` ends the transaction; a `SAVEPOINT` does not. After `ROLLBACK TO sp1`, the transaction is still open.

## DCL: privileges
```sql
GRANT SELECT, INSERT ON Library.Book TO 'reader'@'localhost';
GRANT ALL PRIVILEGES ON Library.* TO 'admin'@'localhost' WITH GRANT OPTION;
REVOKE INSERT ON Library.Book FROM 'reader'@'localhost';
SHOW GRANTS FOR 'reader'@'localhost';
```
Privileges can be object-level (table, view), column-level, or system-level. `WITH GRANT OPTION` lets the grantee pass the privilege on. Roles group privileges for easier administration (`CREATE ROLE`, `GRANT role TO user`). The principle of least privilege says grant only what is needed.

**Exam tip:** Know the difference between `GRANT` (give) and `REVOKE` (take back), and that revoking a granted-with-option privilege can cascade.

## Views
A view is a stored query that behaves like a virtual table.
```sql
CREATE VIEW Overdue AS
SELECT l.loan_id, m.name, b.title, l.due_date
FROM Loan l JOIN Member m USING (member_id)
            JOIN Book b USING (book_id)
WHERE l.due_date < CURRENT_DATE;

SELECT * FROM Overdue;
CREATE OR REPLACE VIEW Overdue AS ... ;   -- update definition
DROP VIEW Overdue;
```
Views provide security (hide columns/rows), simplification (wrap complex joins), and logical independence. They do not store data unless materialized. An updatable view generally needs a single table without aggregates, `DISTINCT`, or `GROUP BY`.

**Exam tip:** `CREATE OR REPLACE VIEW` changes the definition without dropping dependent objects; check updatability rules for DML through views.

## Assertions
An assertion is a database-level constraint that must always hold:
```sql
CREATE ASSERTION salary_limit CHECK (
  NOT EXISTS (SELECT * FROM Employee WHERE salary > 100000)
);
DROP ASSERTION salary_limit;
```
Support varies (standard SQL defines them; many DBMSs implement triggers or `CHECK` constraints instead). They express business rules declaratively, but can be expensive to check on every change.

## Quick self-check
1. Which TCL command undoes part of a transaction?
   - `ROLLBACK TO SAVEPOINT`.
2. What does `WITH GRANT OPTION` allow?
   - The grantee can pass the privilege to other users.
3. Why is a view useful for security?
   - It exposes only selected rows/columns, hiding the rest of the base tables.
