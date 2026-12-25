# Web Programming (CST463) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers the architecture of single-page applications, the database layer behind dynamic sites, the design principles that keep web software maintainable, and the web services and hosting options that tie systems together.

## Single-page applications
A single-page application (SPA) loads one HTML document and updates the view with JavaScript, fetching data from the server as JSON instead of requesting new pages.
- Advantages: fast, app-like interaction; clear client/server separation.
- Disadvantages: initial load size, SEO and accessibility challenges, and the need for history/state management.
- Techniques: client-side routing (hash or History API), component-based views, and REST/GraphQL data access.

**AngularJS** is an early MV* framework for SPAs:
- Directives extend HTML (`ng-app`, `ng-model`, `ng-repeat`).
- Two-way data binding keeps model and view in sync.
- Controllers, services/dependency injection, templating and `$http` for server calls.
```html
<div ng-app="shop" ng-controller="CartCtrl">
  <ul><li ng-repeat="item in items">{{item.name}}: {{item.price}}</li></ul>
</div>
```

## Databases and web development
- **SQL:** relational language for querying structured data: `SELECT`, `INSERT`, `UPDATE`, `DELETE`, `JOIN`, `WHERE`, `GROUP BY`, `ORDER BY`, plus schema definition (`CREATE TABLE`) and transactions (`COMMIT`, `ROLLBACK`).
- **Database APIs:** drivers and libraries that connect application code to a DBMS (e.g. PDO and MySQLi in PHP, `mysql2`/Prisma in Node). They handle connections, parameter binding and result sets.
- **Accessing MySQL in PHP:**
```php
$pdo = new PDO("mysql:host=localhost;dbname=shop", $user, $pass);
$stmt = $pdo->prepare("SELECT name, price FROM items WHERE price < ?");
$stmt->execute([500]);
foreach ($stmt as $row) echo htmlspecialchars($row["name"]);
```
Prepared statements prevent SQL injection; escaping output prevents XSS. Web apps usually use a connection pool, and the server-side layer decides what a user may query.

## Web application design
- **Real-world web software design:** requirements, user roles, data model, page/route map, and non-functional needs (performance, security, accessibility).
- **Principle of layering:** separate presentation (view), application logic (controller/service), domain and data access (model/repository). Layers communicate through interfaces, so each can change independently.
- **Software design patterns in the web context:**
  - MVC/MVVM for UI separation.
  - Front controller for a single request entry point.
  - Repository/DAO for data access.
  - Middleware chain for cross-cutting concerns (logging, auth).
  - Singleton for shared clients; dependency injection to keep code testable.
- **Testing:** unit tests for functions and models, integration tests for APIs and databases, end-to-end tests for browser flows, accessibility and security testing. Automation in CI catches regressions.

## Web services
A web service exposes functionality over HTTP so that other programs can call it.
- **SOAP services:** XML messages described by WSDL, transported over HTTP (or other protocols), with strict contracts and rich WS-* standards; heavier but strongly typed.
- **REST services:** resource-oriented URLs, standard HTTP verbs (`GET`, `POST`, `PUT`, `DELETE`), stateless requests, and representations such as JSON or XML; lightweight and widely used.
- **An example web service:** `GET /api/students/42` returns `{"id":42,"name":"Ada"}` with status 200, or 404 when not found.
- **Web server hosting options:** shared hosting, virtual private servers, dedicated servers, platform-as-a-service, containers/serverless, and self-hosted versus managed. Choice depends on scale, control, cost, and who maintains the server.

**Exam tip:** Compare SOAP and REST in a table: contract, payload, verb usage, state, and tooling.

## Quick self-check
1. **What makes an SPA different from a traditional site?** It loads one document and updates views client-side via data requests instead of full page reloads.
2. **How do prepared statements improve security?** They separate SQL code from data, preventing SQL injection.
3. **What is the core property of REST?** Resource-based stateless communication over standard HTTP methods.
