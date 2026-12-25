# Database Management Systems Lab (CSL333) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This unit moves from individual SQL statements to server-side programming in PL/SQL: blocks with control structures, stored procedures and functions, triggers, packages, and cursors. These constructs let business logic live close to the data and be reused across applications.

## PL/SQL block structure
```sql
DECLARE
  v_count NUMBER;
BEGIN
  SELECT COUNT(*) INTO v_count FROM Loan;
  DBMS_OUTPUT.PUT_LINE('Loans: ' || v_count);
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    DBMS_OUTPUT.PUT_LINE('none');
END;
/
```
A block has an optional declarative section, a mandatory executable section, and an optional exception handler.

## Control structures
```sql
IF v_x > 10 THEN ... ;
ELSIF v_x = 10 THEN ... ;
ELSE ... ;
END IF;

CASE grade
  WHEN 'A' THEN v_msg := 'Excellent';
  WHEN 'B' THEN v_msg := 'Good';
  ELSE v_msg := 'Average';
END CASE;

WHILE v_i <= 5 LOOP
  v_i := v_i + 1;
END LOOP;
```
Also `FOR ... IN ... LOOP` and the basic `LOOP ... EXIT WHEN ... END LOOP`.

**Exam tip:** In `IF-THEN-ELSIF`, conditions are tested in order; the first true branch wins.

## Procedures and functions
```sql
CREATE OR REPLACE PROCEDURE add_loan(p_member IN NUMBER, p_book IN NUMBER) IS
BEGIN
  INSERT INTO Loan(loan_id, member_id, book_id, due_date)
  VALUES (loan_seq.NEXTVAL, p_member, p_book, SYSDATE + 14);
  COMMIT;
END;
/

CREATE OR REPLACE FUNCTION fine_amount(p_days IN NUMBER) RETURN NUMBER IS
BEGIN
  RETURN GREATEST(p_days, 0) * 5;
END;
/
```
Parameters have modes `IN`, `OUT`, `IN OUT`. A procedure performs an action and is called with `EXEC`; a function returns exactly one value and can be used inside SQL expressions.

**Exam tip:** Procedures are invoked as statements; functions are invoked in expressions - that is the standard distinction.

## Triggers
A trigger fires automatically on an event:
```sql
CREATE OR REPLACE TRIGGER trg_loan_audit
AFTER INSERT ON Loan
FOR EACH ROW
BEGIN
  INSERT INTO Audit(msg, at_time)
  VALUES ('loan ' || :NEW.loan_id, SYSDATE);
END;
/
```
Types: row-level vs statement-level, `BEFORE`/`AFTER`/`INSTEAD OF`, and DML vs DDL/system events. `:NEW` and `:OLD` refer to the affected row. Triggers enforce complex integrity rules and audit changes, but too many hide logic and hurt performance.

## Packages
A package groups related procedures, functions, variables, and cursors:
```sql
CREATE OR REPLACE PACKAGE lib_pkg AS
  PROCEDURE add_loan(p_member NUMBER, p_book NUMBER);
  FUNCTION fine_amount(p_days NUMBER) RETURN NUMBER;
END lib_pkg;
/
CREATE OR REPLACE PACKAGE BODY lib_pkg AS
  PROCEDURE add_loan(...) IS BEGIN ... END;
  FUNCTION fine_amount(...) RETURN NUMBER IS BEGIN ... END;
END lib_pkg;
/
```
The specification is the public interface; the body holds the implementation. Packages support encapsulation and session state.

## Cursors
A cursor is a pointer to a result set.
```sql
DECLARE
  CURSOR c_loans IS SELECT loan_id, due_date FROM Loan;
  v_id Loan.loan_id%TYPE;
  v_due Loan.due_date%TYPE;
BEGIN
  OPEN c_loans;
  LOOP
    FETCH c_loans INTO v_id, v_due;
    EXIT WHEN c_loans%NOTFOUND;
    DBMS_OUTPUT.PUT_LINE(v_id || ' ' || v_due);
  END LOOP;
  CLOSE c_loans;
END;
/
```
Implicit cursors are created for every DML statement; explicit cursors are declared and controlled with `OPEN`, `FETCH`, `CLOSE`. Attributes: `%FOUND`, `%NOTFOUND`, `%ROWCOUNT`, `%ISOPEN`. `FOR` loops make cursors simpler (`FOR r IN c_loans LOOP ...`).

## Quick self-check
1. Which parameter mode can return a value to the caller?
   - `OUT` (or `IN OUT`).
2. What does `:NEW` refer to in a row-level trigger?
   - The new row value for `INSERT`/`UPDATE`.
3. Which cursor attribute tells whether the last `FETCH` returned a row?
   - `%FOUND` (its negation is `%NOTFOUND`).
