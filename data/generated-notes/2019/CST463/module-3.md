# Web Programming (CST463) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module moves to server-side and component-based development: Node.js for JavaScript on the server, PHP as the classic server-side language, and React for building user interfaces from components.

## Node.js
Node.js is a JavaScript runtime built on Chrome's V8 engine.
- **Architecture:** single-threaded event loop plus a thread pool for expensive I/O; non-blocking, asynchronous I/O; callbacks, Promises and `async/await`; npm as the package ecosystem.
- **Working with Node.js:** modules (`require`/`import`), built-in modules (`fs`, `http`, `path`), `package.json`, environment variables, and streams.
```js
const http = require("http");
http.createServer((req, res) => {
  res.writeHead(200, {"Content-Type": "text/plain"});
  res.end("Hello from Node");
}).listen(3000);
```
- **Adding Express:** a minimal web framework: routing (`app.get("/", handler)`), middleware (`app.use(express.json())`), request/response objects, static files, and error handling.
```js
const express = require("express");
const app = express();
app.get("/api/hello", (req, res) => res.json({msg: "hi"}));
app.listen(3000);
```
Node is good for I/O-heavy, real-time applications (chat, APIs); CPU-heavy work needs worker threads or clustering.

## PHP
PHP is a server-side scripting language embedded in HTML.
- **What is server-side development?** Code runs on the server, produces HTML (or JSON), and the browser only receives the result; it can access databases and files securely.
- **Quick tour:** `<?php ... ?>`, variables with `$`, `echo`, string interpolation, `$_GET`/`$_POST`/`$_SESSION`.
- **Program control:** `if`, `switch`, `while`, `for`, `foreach`.
- **Functions:** `function add($a, $b) { return $a + $b; }`, default and variadic parameters.
- **Arrays:** indexed and associative (`$row["name"]`), plus `array_map`, `count`, `sort`.
- **Classes and objects:** `class Student { public $name; function __construct($n){$this->name=$n;} }`; inheritance, interfaces, visibility.
- **Object-oriented design:** encapsulate data, program to interfaces, and separate concerns (controller, model, view).
```php
<?php
$name = $_POST["name"] ?? "guest";
echo htmlspecialchars("Hello " . $name);
?>
```

## React
React is a JavaScript library for building user interfaces.
- **ReactJS foundations:** declarative UI, a virtual DOM for efficient updates, one-way data flow, JSX syntax, and state with hooks (`useState`, `useEffect`).
- **The philosophy of React:** UI = f(state); compose small pieces rather than mutate the DOM directly.
- **What is a component?** A reusable, independent unit that returns elements; components are nested into a tree.
- **Built-in components:** `div`, `input`, `fragment`, and props are the inputs to user-defined components.
- **User-defined components:** `function Greeting(props) { return <h1>Hello {props.name}</h1>; }`, rendered as `<Greeting name="Ada" />`.
- **Types of components:** class components (`class X extends React.Component`, lifecycle methods) and function components (with hooks).
- **Function vs class components:** function components are simpler, use hooks, and are the modern default; class components use `this.state`/`this.setState` and lifecycle methods, and have historically had more features. Both can coexist.

**Exam tip:** Be ready to write a small React component and explain state vs props: state is internal and mutable, props are external and read-only.

## Quick self-check
1. **Why is Node.js called non-blocking?** I/O operations run asynchronously in the event loop instead of blocking the single main thread.
2. **What is the difference between `$_GET` and `$_POST`?** `$_GET` holds URL query parameters; `$_POST` holds form data sent in the request body.
3. **What is the virtual DOM?** An in-memory copy of the UI that React diffs to apply minimal real-DOM updates.
