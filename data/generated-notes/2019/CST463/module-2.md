# Web Programming (CST463) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module adds behaviour to web pages with client-side JavaScript: the language itself, the Document Object Model for manipulating the page, asynchronous requests with AJAX, and the jQuery library that simplifies common tasks.

## Client-side scripting with JavaScript
JavaScript runs in the browser and can react to events, change the page and talk to servers.
- **Data types:** `number`, `string`, `boolean`, `undefined`, `null`, `object` (including arrays and functions); `let`/`const` for block scope, `var` for function scope.
- **Conditionals:** `if/else`, `switch`, ternary `? :`.
- **Loops:** `for`, `while`, `do...while`, `for...of`, `for...in`.
- **Arrays:** `push`, `pop`, `map`, `filter`, `reduce`, `slice`, `splice`.
- **Objects:** key-value collections, `{name: "Ada", age: 36}`, accessed as `obj.name` or `obj["name"]`.
- **Function declarations vs function expressions:** declarations are hoisted (`function f(){}`), expressions are not (`const f = function(){}`), and arrow functions `x => x*2` bind `this` lexically.
- **Nested functions** and closures: an inner function keeps access to the outer function's variables even after the outer returns - the basis of modules and callbacks.

## The Document Object Model
The DOM is the in-memory tree representation of the page.
- **Nodes and NodeLists:** every element, attribute and text is a node; `childNodes` and `querySelectorAll` return NodeLists (array-like, often live).
- **Document object:** the entry point (`document.title`, `document.cookie`, `document.createElement`).
- **Selection methods:** `getElementById`, `getElementsByClassName`, `querySelector`, `querySelectorAll`.
- **Element node object:** `textContent`, `innerHTML`, `setAttribute`, `classList`, `style`, `appendChild`, `remove`.
- **Event types:** `click`, `submit`, `keydown`, `change`, `load`, handled with `addEventListener(event, handler)`; events bubble up the tree.

## AJAX and CORS
Ajax (Asynchronous JavaScript and XML) fetches data without reloading the page.
```js
fetch("/api/items")
  .then(r => r.json())
  .then(data => render(data))
  .catch(err => console.error(err));
```
- **Making asynchronous requests:** `fetch` returns a Promise; `async/await` makes it look synchronous. `XMLHttpRequest` is the older API.
- **Complete control over AJAX:** set method, headers, body, timeout, and error handling; choose JSON, XML or text as the response type.
- **Cross-Origin Resource Sharing (CORS):** the browser blocks cross-origin reads by default (same-origin policy); the server must reply with `Access-Control-Allow-Origin` (and related headers) to allow them. CORS is a server-side permission, not a client workaround.

## jQuery
jQuery is a small library that smooths over browser differences.
- **Foundations / including jQuery:** a `<script src>` from a CDN or local file; the `$` (or `jQuery`) function.
- **Selectors:** `$("#id")`, `$(".class")`, `$("ul li:first")` - CSS syntax plus jQuery extensions.
- **Common element manipulations:** `.text()`, `.html()`, `.attr()`, `.addClass()`, `.css()`, `.append()`, `.show()/.hide()`, chaining.
- **Event handling:** `$("button").on("click", function(){ ... })`, delegation with `.on("click", "li", handler)`, and `$(document).ready(...)`.

**Exam tip:** Compare vanilla DOM and jQuery versions of the same operation; the chaining and cross-browser benefit is the point.

## Quick self-check
1. **What is the same-origin policy?** A browser rule that restricts scripts from reading resources of a different origin; CORS relaxes it with server permission.
2. **Difference between `let` and `var`?** `let` is block-scoped; `var` is function-scoped and hoisted.
3. **What does a NodeList contain?** The selected nodes (elements and/or text nodes) returned by DOM queries.
