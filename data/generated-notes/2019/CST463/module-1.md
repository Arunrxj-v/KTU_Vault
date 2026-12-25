# Web Programming (CST463) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module builds static web pages: structure with HTML5, presentation with CSS, and data description with XML. It covers the core elements, the CSS box model and positioning, and how XML documents are validated and namespaced.

## HTML5 basics
HTML5 describes the structure of a document with elements and attributes. A minimal page:
```html
<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Demo</title></head>
<body><h1>Hello</h1><p>First HTML5 example.</p></body></html>
```
- **Headings** `h1`-`h6`, **paragraphs** `p`, **special characters** as entities (`&lt;`, `&amp;`, `&copy;`), **horizontal rule** `hr`.
- **Linking** with `a href`, including **internal linking** via fragment IDs (`href="#section2"` or `mailto:`, `tel:`).
- **Images:** `img src alt width height`; `alt` is required for accessibility.
- **Lists:** unordered `ul`, ordered `ol`, description `dl`.
- **Tables:** `table`, `tr`, `th`, `td`, `caption`, `thead`, `tbody`.
- **Forms:** `form`, `input`, `label`, `select`, `textarea`, `button`.
- **Meta elements:** `charset`, `viewport`, `description`, `keywords`.
- **HTML5 input types:** `email`, `url`, `tel`, `number`, `range`, `date`, `color`, `search`, `password`, plus the **`datalist`** element with the **`autocomplete`** attribute for suggestions.
- **Page-structure elements:** `header`, `nav`, `main`, `section`, `article`, `aside`, `footer` - semantic elements that improve accessibility and SEO.

**Exam tip:** Know the difference between block and inline elements, and the HTML5 semantic tags.

## Styling with CSS
- **Inline style:** `<p style="color:red">` - highest specificity, worst for maintainability.
- **Embedded style sheet:** `<style>` in the head, applying to one page.
- **External style sheet:** `<link rel="stylesheet" href="site.css">` - reusable and cacheable.
- **Selectors:** element, `.class`, `#id`, descendant `div p`, pseudo-class `a:hover`, attribute selectors.
- **Positioning:**
  - **Absolute:** removed from flow, positioned relative to the nearest positioned ancestor; `top/left` offsets.
  - **Relative:** keeps its space but is offset from its normal position; also establishes a containing block.
  - **`z-index`** controls stacking order of positioned elements.
  - **`span`** is an inline container for styling parts of text.
- **Backgrounds and dimensions:** `background`, `width`, `height`, `max-width`, `overflow`.
- **Box model and text flow:** content + padding + border + margin; `box-sizing: border-box` includes padding and border in the width. Floats and `display` affect text flow.
- **Media types and queries:** `@media screen and (max-width: 600px) { ... }` makes a page responsive.
- **Drop-down menus:** `ul li ul` hidden with `display:none` and shown on `li:hover`.

**Exam tip:** Draw the box model with all four layers and label them.

## XML
- **XML basics:** a text format for marking up structured data with elements, attributes and a prolog (`<?xml version="1.0"?>`). Every element must be closed and properly nested; there is one root element.
```xml
<book isbn="123"><title>Web</title><author>R</author></book>
```
- **Structuring data:** elements for content, attributes for metadata, and a tree model (DOM) for processing.
- **Namespaces:** `xmlns` and prefixes avoid name clashes, e.g. `<h:table xmlns:h="http://www.w3.org/TR/html4/">`.
- **DTDs:** define the allowed elements, attributes and order; internal (`<!DOCTYPE root [...]>`) or external. XML Schema is the modern alternative.
- **XML vocabularies:** standard formats such as RSS, SVG, SOAP and XHTML.

## Quick self-check
1. **What do the four layers of the CSS box model mean?** Content, padding, border and margin, from inside out.
2. **When is absolute positioning relative to?** The nearest positioned ancestor (or the initial containing block).
3. **What is a namespace in XML?** A prefix bound to a URI that qualifies element names to avoid clashes.
