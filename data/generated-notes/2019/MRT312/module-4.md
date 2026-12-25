# Object Oriented Programming (MRT312) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers Java event handling with the delegation model and database programming with JDBC. It describes event classes, sources and listeners, then creating and executing SQL queries from Java.

## Event handling mechanisms
Event handling lets a program respond to user or system actions.
- An event is an object describing something that happened (button click, key press, window closing).
- Event source generates the event; event listener receives it and responds.
- The delegation event model: the source registers listeners and dispatches events to them, separating UI code from response code.
- Listener registration: `source.addActionListener(listener)`; removal with `removeActionListener`.
**Exam tip:** Describe the three roles: source, event object, listener.

## Event classes, sources and listener interfaces
Java's `java.awt.event` package organizes events.
- `ActionEvent` (button, menu), `MouseEvent`, `KeyEvent`, `WindowEvent`, `ItemEvent`, `AdjustmentEvent`.
- Sources include `Button`, `TextField`, `Checkbox`, `Window`, `Scrollbar`.
- Listener interfaces: `ActionListener` (`actionPerformed`), `MouseListener`, `KeyListener`, `WindowListener`, `ItemListener`.
- Adapter classes provide empty implementations for convenience (e.g., `MouseAdapter`).
- An event handler can be implemented by a class, an anonymous inner class, or a lambda expression for functional interfaces.
**Exam tip:** Match each event class with its listener interface and handler method; tables of these pairs are commonly asked.

## JDBC overview
Java Database Connectivity is an API for interacting with relational databases.
- Components: `DriverManager`/`DataSource`, `Connection`, `Statement`/`PreparedStatement`, `ResultSet`.
- Steps: load/register the driver, obtain a connection (`DriverManager.getConnection(url, user, password)`), create a statement, execute SQL, process results, close resources.
- `PreparedStatement` precompiles SQL and prevents SQL injection; `CallableStatement` invokes stored procedures.
- Transactions: `connection.setAutoCommit(false)`, `commit()` and `rollback()`.
**Exam tip:** Always close `ResultSet`, `Statement` and `Connection` (try-with-resources); leaks are a frequent exam point.

## Executing queries: create table, insert, select, delete
SQL statements are executed through `Statement` or `PreparedStatement`.
- Create: `stmt.executeUpdate("CREATE TABLE Student (id INT PRIMARY KEY, name VARCHAR(50))")`.
- Insert: `stmt.executeUpdate("INSERT INTO Student VALUES (1, 'Anu')")`.
- Select: `ResultSet rs = stmt.executeQuery("SELECT * FROM Student")`, then iterate with `rs.next()` and `rs.getInt("id")`, `rs.getString("name")`.
- Delete: `stmt.executeUpdate("DELETE FROM Student WHERE id = 1")`.
- `executeUpdate` returns the affected row count; `executeQuery` returns a `ResultSet`.
**Exam tip:** Use `executeQuery` for SELECT and `executeUpdate` for INSERT, UPDATE, DELETE, DDL.

## Quick self-check
1. Which model does Java use for events? Answer: The delegation event model.
2. Which method handles an `ActionEvent`? Answer: `actionPerformed(ActionEvent e)`.
3. Which JDBC method runs a SELECT? Answer: `executeQuery`, returning a `ResultSet`.
