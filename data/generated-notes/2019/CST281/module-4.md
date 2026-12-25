# OBJECT ORIENTED PROGRAMMING (CST281) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies OOP to real applications. It covers SOLID design principles, Swing GUI fundamentals (AWT comparison, MVC, controls, layout managers), event handling with the delegation model, and database programming with JDBC, ending with CRUD operations.

## SOLID Principles
SOLID is five design principles: Single Responsibility (a class should have one reason to change), Open-Closed (open for extension, closed for modification), Liskov Substitution (subtypes must be usable in place of their base type), Interface Segregation (many specific interfaces beat one general one), and Dependency Inversion (depend on abstractions, not concretions). They guide maintainable, testable OO design.

## AWT Overview and Swing versus AWT
AWT (Abstract Window Toolkit) is Java's original GUI toolkit; its components are heavyweight, delegating to native peer widgets. Swing is built on AWT but its components are lightweight, drawn by Java and more consistent across platforms. Swing offers richer controls, pluggable look-and-feel, and better customisation; AWT still supplies foundations such as layouts, events and graphics.

## Swing Features, MVC, Components, Containers and Packages
Swing supports pluggable look-and-feel, double buffering and toolbar/action support. It follows the Model-View-Controller idea: the model holds data, the view renders, the controller handles input. Containers (JFrame, JPanel, JDialog) hold components (JButton, JLabel...). Packages include javax.swing, javax.swing.event and javax.swing.table. Top-level containers host a content pane with the component hierarchy.

## Swing Controls: JFrame, JLabel, Buttons and JTextField
A JFrame is the top-level window with title bar and content pane: `JFrame f = new JFrame("Demo"); f.setSize(400,300); f.setVisible(true);`. JLabel displays text or images. JButton triggers actions; JTextField accepts single-line input with getText() and setText(). Controls are added to the frame's pane and configured with fonts, borders and tooltips.

## Layout Managers
Layout managers arrange components automatically: FlowLayout (left to right, wraps), BorderLayout (north/south/east/west/centre; the JFrame default for its content pane), GridLayout (equal cells), BoxLayout (single row/column), CardLayout (stacked panels) and GridBagLayout (the most flexible, with constraints). Null layout allows absolute positioning but is not portable across screens.

## Event Handling: Delegation Event Model
In the delegation model an event source registers a listener; when an event occurs, the source calls the listener's method. For a button: `button.addActionListener(e -> System.out.println("clicked"));`. This separates the component from the reaction and replaced the older inheritance-based model where a container overrode handleEvent. Listeners can be separate classes, inner classes, anonymous classes or lambdas.

## Event Classes, Sources and Listener Interfaces
Sources generate events: JButton (ActionEvent), JTextField (ActionEvent), mouse events (MouseEvent), window events (WindowEvent), key events (KeyEvent). Event classes extend AWTEvent and carry details (getSource(), coordinates, key code). Listener interfaces (ActionListener, MouseListener, KeyListener, WindowListener) define callback methods; adapters such as MouseAdapter provide empty defaults so only needed methods are overridden.

## JDBC Overview, Types, Steps and Components
JDBC (Java Database Connectivity) is an API for talking to relational databases. Driver types range from type 1 (JDBC-ODBC bridge), type 2 (native API), type 3 (middleware/network server) to type 4 (pure Java, most common today). Core components are DriverManager, Connection, Statement/PreparedStatement, ResultSet and SQLException. Steps: load/register the driver, obtain a connection, create a statement, execute SQL, process results, close resources.

## Connection Establishment, SQL and ResultSet
`Connection con = DriverManager.getConnection("jdbc:mysql://localhost:3306/db", user, pass);` opens a connection. SQL fundamentals: CREATE TABLE, INSERT, SELECT ... WHERE, UPDATE and DELETE. A Statement executes a query returning a ResultSet; `while (rs.next()) { rs.getInt("id"); rs.getString("name"); }` iterates rows. PreparedStatement with placeholders avoids SQL injection and supports parameters.

## CRUD Operations with JDBC
Create: `PreparedStatement ps = con.prepareStatement("INSERT INTO student(name) VALUES(?)"); ps.setString(1, "Arun"); ps.executeUpdate();`. Read: execute a SELECT and iterate the ResultSet. Update: `UPDATE student SET name=? WHERE id=?`. Delete: `DELETE FROM student WHERE id=?`. Always close ResultSet, Statement and Connection (try-with-resources), and handle SQLException to keep the application robust.

## Quick self-check
1. What does the S in SOLID stand for? Single Responsibility Principle.
2. Which layout is the default for a JFrame's content pane? BorderLayout.
3. Which JDBC driver type is a pure-Java driver? Type 4.
