# OBJECT ORIENTED PROGRAMMING (EET352) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers graphical user interfaces with Swing and database access with JDBC. It explains the Swing component model, layout managers and event handling, then shows how Java applications connect to databases and execute SQL. Together they enable desktop applications with persistent data.

## Swing Fundamentals
- Swing is part of the Java Foundation Classes (javax.swing) and is platform-independent.
- Key features: lightweight components, pluggable look and feel, rich widgets and MVC architecture.
- Swing components are drawn by Java itself rather than the native windowing system.
- Thread safety: UI updates should occur on the Event Dispatch Thread (EDT).

## Model View Controller (MVC)
- Model: the application data and logic.
- View: the visual representation of the model.
- Controller: interprets user input and updates the model or view.
- Swing separates these roles: e.g. JTable's TableModel, JList's ListModel and UI delegates.

## Components and Containers
- Containers hold components: JFrame (top-level window), JPanel, JDialog.
- Components: JLabel, JButton, JTextField, JTextArea, JCheckBox, JRadioButton, JList, JTable.
- Containers may themselves be added to other containers, forming a hierarchy.
- Swing packages: javax.swing, javax.swing.event, java.awt (for layout and events).

## Swing Layout Managers
- FlowLayout: left-to-right wrapping (default for JPanel).
- BorderLayout: five regions (North, South, East, West, Center) (default for JFrame content pane).
- GridLayout: equal-sized cells in a grid.
- GridBagLayout: flexible constraint-based layout for complex forms.
- Others: BoxLayout, CardLayout, and null layout (absolute positioning).

**Exam tip:** Know which layout manager is the default for JFrame and JPanel.

## Event Handling in Swing: Delegation Event Model
- Event source generates an event object; listeners registered with the source receive it.
- The source–listener separation is the delegation model.
- A listener implements a listener interface, e.g. ActionListener with actionPerformed(ActionEvent e).
- Registration: button.addActionListener(this);
- Common event classes: ActionEvent, MouseEvent, KeyEvent, WindowEvent.

## Event Handling Using Swing Components
- JFrame: window events (WindowListener/WindowAdapter) and default close operation.
- JLabel: normally not interactive but can be updated in response to other events.
- JButton: ActionListener handles clicks.
- JTextField: ActionListener (on Enter) and DocumentListener (on text changes); getText() reads the content.

**Exam tip:** Write a small complete program with a JFrame, a JButton and an action listener; this is a common lab exam question.

## JDBC Architecture
- JDBC (Java Database Connectivity) provides a standard API for relational databases.
- Layers: Java application → JDBC API → JDBC driver manager → database-specific driver → database.
- Driver types: JDBC-ODBC bridge (legacy), native-API driver, network-protocol driver and thin driver.
- Key interfaces: DriverManager, Connection, Statement, PreparedStatement, ResultSet.

## Creating and Executing Queries
- Load/register the driver (or use JDBC 4 auto-loading) and obtain a connection: Connection con = DriverManager.getConnection(url, user, password);
- Create a statement: Statement st = con.createStatement();
- Execute SQL: st.executeUpdate() for create table, insert, delete and update; st.executeQuery() for select.
- Process a ResultSet row by row with next() and getXxx() accessors.
- Use PreparedStatement with parameters to avoid SQL injection; close resources in finally or try-with-resources.

**Exam tip:** Be able to write the full sequence: connect, execute, process the result set, close.

## Quick self-check
1. Which layout manager is the default for a JFrame content pane? → BorderLayout.
2. What is the delegation event model? → The event source notifies registered listeners, which handle the event.
3. Which JDBC method is used for a SELECT query? → executeQuery(), returning a ResultSet.
