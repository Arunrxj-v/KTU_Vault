# Foundations of Computing: From Hardware Essentials to Web Design (GXEST203) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces web design basics: how web content is delivered, HTML/XHTML, CSS and JavaScript. The goal is to build a simple interactive page and understand how the three languages divide responsibility.

## Understanding web content delivery
1. The browser resolves the site name with **DNS** and connects to the **web server** (HTTP/HTTPS).
2. The server returns an HTML document.
3. The browser parses the HTML, fetches linked CSS, images and scripts, builds the DOM and renders the page.
4. JavaScript then makes the page interactive.
- **HTTP** is request-response; methods include GET, POST, PUT and DELETE.
- Static content is served as stored; dynamic content is generated per request.

## HTML and XHTML connections
**HTML** (HyperText Markup Language) describes the structure and meaning of page content with elements and attributes.
```html
<!DOCTYPE html>
<html>
<head><title>My Page</title></head>
<body>
  <h1>Hello</h1>
  <p>First paragraph.</p>
  <a href="https://example.com">Link</a>
</body>
</html>
```
- **XHTML** is HTML expressed as well-formed XML: every tag closed, tags lowercase, attributes quoted, one root element.
- HTML5 is more forgiving; XHTML enforces strict syntax.
- Common elements: headings, `p`, `ul`/`ol`, `img`, `a`, `table`, `div`, `form`, `input`.

## Cascading Style Sheets (CSS)
**CSS** controls presentation, separating style from structure.
```css
body { font-family: Arial, sans-serif; }
h1 { color: #1a73e8; }
.card { border: 1px solid #ccc; padding: 8px; }
```
- Syntax: selector { property: value; }.
- Selectors: element, class (`.card`), id (`#main`), descendants.
- The box model: content, padding, border, margin.
- "Cascading" means styles come from author, user and browser sheets, with specificity and order deciding conflicts.
- External style sheets are linked with `<link rel="stylesheet" href="style.css">`.

## Understanding JavaScript
**JavaScript** adds behaviour to the page, running in the browser.
```javascript
const input = document.getElementById("name");
document.getElementById("btn").addEventListener("click", () => {
  alert("Hello " + input.value);
});
```
- Variables: `let`/`const`; functions; objects and arrays.
- DOM manipulation changes page content; event listeners respond to clicks, typing and page events.
- Validation checks input before submission (e.g. empty field, pattern match).
**Exam tip:** Be able to state the division of labour: HTML = structure, CSS = presentation, JavaScript = behaviour.

## Quick self-check
1. Which language controls page structure? — HTML.
2. How does XHTML differ from HTML? — It must be well-formed XML (closed, lowercase tags, quoted attributes).
3. What does the CSS box model consist of? — Content, padding, border and margin.
