# Database Management Systems Lab (CSL333) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This unit is the core of practical SQL: changing rows with DML, using built-in and aggregate functions, shaping result sets with `ORDER BY`, `GROUP BY` and `HAVING`, and combining tables with joins, set operators and nested queries. These constructs appear in nearly every later lab and in the end-semester exam.

## DML: insert, update, delete, query
```sql
INSERT INTO Book (book_id, title, price) VALUES (10, 'DB Systems', 450);

UPDATE Book SET price = price * 1.10 WHERE book_id = 10;

DELETE FROM Book WHERE price < 100;

SELECT title, price FROM Book
WHERE price BETWEEN 200 AND 500
ORDER BY price DESC;
```
Always test the `WHERE` clause with a `SELECT` first - an update or delete without a condition affects every row. Wrap risky changes in a transaction.

**Exam tip:** `DELETE` removes rows (can be rolled back); `TRUNCATE` empties a table quickly but is usually DDL and not row-wise rollback-able.

## Built-in functions
- **String:** `UPPER`, `LOWER`, `LENGTH`, `SUBSTR`, `CONCAT`, `TRIM`, `REPLACE`, `INSTR`.
- **Numeric:** `ROUND`, `TRUNC`, `CEIL`, `FLOOR`, `MOD`, `ABS`, `POWER`.
- **Date/time:** `SYSDATE`/`CURRENT_DATE`, `NOW()`, `DATEDIFF`, `DATE_ADD`, `EXTRACT`.
- **Casting/conditional:** `CAST`, `COALESCE`, `NULLIF`, `CASE WHEN ... THEN ... ELSE ... END`.

```sql
SELECT UPPER(name), ROUND(salary/12, 2), COALESCE(phone, 'NA')
FROM Employee;
```

**Exam tip:** `NULL` is unknown, not zero: use `IS NULL`/`IS NOT NULL`, and remember `NULL + 5` is `NULL`.

## Aggregate functions
`COUNT`, `SUM`, `AVG`, `MIN`, `MAX` collapse many rows into one value.
```sql
SELECT COUNT(*) AS members,
       AVG(price) AS avg_price,
       MAX(price) AS costliest
FROM Book;
```
`COUNT(*)` counts rows; `COUNT(col)` skips `NULL`s. Aggregate functions ignore `NULL` (except `COUNT(*)`).

## ORDER BY, GROUP BY and HAVING
```sql
SELECT branch, COUNT(*) AS staff, AVG(salary) AS avg_sal
FROM Employee
GROUP BY branch
HAVING COUNT(*) > 5
ORDER BY avg_sal DESC;
```
Execution order is roughly `FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY`. `WHERE` filters rows before grouping; `HAVING` filters groups after aggregation. Every non-aggregated column in `SELECT` must appear in `GROUP BY`.

**Exam tip:** "Filter before grouping" = `WHERE`; "filter after grouping" = `HAVING`.

## Set operators
`UNION` (distinct), `UNION ALL` (keeps duplicates), `INTERSECT`, `MINUS`/`EXCEPT` combine result sets. Both queries must have the same number and compatible types of columns.
```sql
SELECT member_id FROM Loan
UNION
SELECT member_id FROM Reservation;
```

## Nested queries and joins
A subquery runs inside another statement:
```sql
SELECT title FROM Book
WHERE price > (SELECT AVG(price) FROM Book);

SELECT m.name, l.due_date
FROM Member m
JOIN Loan l ON m.member_id = l.member_id
WHERE l.due_date < CURRENT_DATE;
```
Join types: `INNER` (matching rows), `LEFT`/`RIGHT` (keep one side), `FULL` (keep both), `CROSS` (Cartesian product), and self-joins. Correlated subqueries reference the outer query and run per row; `EXISTS` is often efficient for them.

**Exam tip:** A join and a nested query can often solve the same problem - prefer the join when you need columns from both tables.

## Quick self-check
1. Which clause filters groups rather than rows?
   - `HAVING`.
2. What is the difference between `UNION` and `UNION ALL`?
   - `UNION` removes duplicates; `UNION ALL` keeps them.
3. Which join keeps unmatched rows from the left table?
   - `LEFT JOIN`.
