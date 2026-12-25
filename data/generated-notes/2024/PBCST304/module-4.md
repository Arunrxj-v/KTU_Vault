# Object Oriented Programming (PBCST304) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module combines good design with practical Java application development. It explains the SOLID principles, Swing-based GUI construction, the event delegation model, and database access with JDBC and basic SQL.

## SOLID principles
Five design principles for maintainable object-oriented code:
- **S - Single Responsibility:** a class should have one reason to change.
- **O - Open/Closed:** open for extension, closed for modification (add behaviour via new classes, not edits).
- **L - Liskov Substitution:** subclasses must be usable wherever the parent is expected.
- **I - Interface Segregation:** many small interfaces beat one fat interface.
- **D - Dependency Inversion:** depend on abstractions, not concretions (inject an interface).
**Exam tip:** Name each principle, define it in one line and give a Java example (e.g., a Payment interface injected into a PaymentProcessor).

## Swing fundamentals: AWT to Swing
Swing is a lightweight GUI toolkit built on AWT.
- AWT uses heavyweight, platform-dependent peer components; Swing components (J-prefixed) are lightweight, pure-Java and drawn by the framework.
- Key features: pluggable look and feel, MVC separation, rich component set, platform independence.
- MVC: the model holds data, the view displays it, the controller handles input.
- Packages: javax.swing (components), java.awt (layout managers, events), java.awt.event.
**Exam tip:** Compare Swing vs AWT on weight, look and feel, and component set - a standard 5-mark question.

## Swing controls, containers and layout managers
- Containers: JFrame (top-level window), JPanel (grouping), JDialog.
- Controls: JLabel, JButton, JTextField, JTextArea, JCheckBox, JComboBox, JList.
- Layout managers: FlowLayout (sequential), BorderLayout (five regions - default for JFrame), GridLayout (equal grid), BoxLayout, GridBagLayout (flexible).
- A basic window: JFrame frame = new JFrame("Title"); frame.add(new JButton("OK")); frame.setSize(300,200); frame.setVisible(true);
**Exam tip:** Remember JFrame's content pane and that BorderLayout is its default - small details worth marks.

## Event handling and the delegation event model
A GUI reacts to events through the delegation model: a source generates an event and notifies registered listeners.
- Steps: create a component, implement or supply a listener (e.g., ActionListener), register with addActionListener(), implement actionPerformed(ActionEvent e).
- Event classes: ActionEvent, MouseEvent, KeyEvent, WindowEvent; sources are components; listener interfaces (ActionListener, MouseListener...) define handler methods.
- Handler styles: separate class, anonymous inner class, lambda (for functional interfaces).
**Exam tip:** Write a complete button-click example - the exam often asks for source → event → listener → handler explicitly.

## JDBC overview, types and components
JDBC (Java Database Connectivity) is the standard API for relational databases.
- **Types:** Type 1 JDBC-ODBC bridge (deprecated), Type 2 native-API driver, Type 3 network-protocol driver, Type 4 thin pure-Java driver (most common today).
- Common components: DriverManager, Connection, Statement / PreparedStatement, ResultSet, SQLException.
**Exam tip:** Know which driver type is pure Java (Type 4) and why it is preferred.

## Connection establishment and core steps
The standard sequence:
1. Load/register the driver (often automatic with modern drivers).
2. Obtain a connection: Connection con = DriverManager.getConnection(url, user, password); the URL looks like jdbc:mysql://host/db.
3. Create a statement or prepared statement.
4. Execute a query or update.
5. Process the ResultSet.
6. Close resources (try-with-resources is best practice).
**Exam tip:** Use PreparedStatement to prevent SQL injection and mention why in one line.

## SQL fundamentals and CRUD with JDBC
- Basic SQL: SELECT columns FROM table WHERE condition; INSERT INTO t VALUES(...); UPDATE t SET c=... WHERE ...; DELETE FROM t WHERE ...
- ResultSet is a cursor: rs.next() moves row by row; rs.getInt("id"), rs.getString("name") read columns.
- CRUD operations: Create = INSERT, Read = SELECT, Update = UPDATE, Delete = DELETE, each executed through JDBC statements.
**Exam tip:** A typical project question asks for a small Swing + JDBC form - practise wiring a text field to an INSERT via a PreparedStatement.

## Quick self-check
1. **Which SOLID principle says "depend on abstractions"?** Dependency inversion.
2. **What is the default layout of a JFrame content pane?** BorderLayout.
3. **Which JDBC type is a pure-Java driver?** Type 4, the thin driver.
