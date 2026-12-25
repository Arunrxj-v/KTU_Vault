# Programming In Python (CST362) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces graphical output and event-driven programs. It starts with terminal-based graphics and the Turtle library, then basic image processing, and ends with GUI programming using widgets, labels, images and text entry.

## Terminal-Based Graphics
- Before pixels, graphics can be drawn with characters: `print('*' * n)` builds bars, and loops draw boxes, triangles and simple histograms.
- Character grids are useful for games such as snake or minesweeper; a 2D list represents the screen buffer.
- Advantages: no dependencies and easy debugging; disadvantages: low resolution and no color (except ANSI escape codes).

## Simple Graphics with Turtle
- `import turtle` creates a drawing window and a turtle with a position and heading.
- Movement: `forward(d)`, `backward(d)`, `right(a)`, `left(a)`, `goto(x, y)`, `setheading(a)`; drawing: `pendown()`, `penup()`.
- 2D shapes: a square is four times `forward(s); left(90)`; generalize to polygons with `left(360/n)`, and draw circles with `circle(r)`.
- Colors: `color("red")`, `pencolor`, `fillcolor`, plus `begin_fill()` / `end_fill()` to fill shapes.
- **RGB system:** colors combine red, green and blue values (0-255). `turtle.colormode(255); color((r, g, b))` selects a custom color; hex codes like `#FF8800` are equivalent.
- A case study: drawing a colorful spiral or a house - decompose it into functions such as `draw_roof`, `draw_wall`.

## Image Processing with Inbuilt Functions
- An image is a grid of pixels, each holding RGB(A) values; libraries such as `PIL`/`Pillow` expose it as an object.
- Basic operations: `Image.open(path)`, `resize`, `rotate`, `crop`, `convert("L")` for grayscale, `save`.
- Filters: blur, sharpen and edge enhancement via `ImageFilter`; point operations transform each pixel (for example, inverting colors).
- Display the result with `image.show()` or inside a GUI label.

## GUI Programming and Event-Driven Model
- A GUI program waits for **events** (clicks, key presses, window resizes) and calls handlers registered for each event; this inverts the flow of a console program.
- The **event loop** dispatches events to callbacks until the window closes.
- `tkinter` is the standard library choice: `root = Tk()`, widgets are created and packed or gridded, then `root.mainloop()` runs the loop.

## Windows, Labels and Displaying Images
- `Tk()` creates the main window; set its title and geometry with `root.title("...")`, `root.geometry("400x300")`.
- `Label(root, text="Hello", font=("Arial", 14))` displays text; `pack()` or `grid(row=, column=)` places it.
- Displaying an image requires `PhotoImage(file="pic.png")` (PNG/GIF in standard tkinter) and a label with `image=...`; keep a reference to the image object or it is garbage-collected.
- Widgets common in a simple form: `Entry`, `Button`, `Text`, `Canvas`, `Frame`.

## Input Text Entry and Events
- `Entry` creates a one-line text field; read it with `entry.get()` and set it with `entry.insert(0, "text")`.
- A `Button` connects to a callback: `Button(root, text="OK", command=handler)`.
- Bind events with `widget.bind("<Return>", handler)` or `root.bind("<Key>", handler)`; the handler receives an event object with fields such as `event.widget`, `event.x`, `event.y`.
- Validate input (`str.isdigit()`, `try/except ValueError`) before converting with `int()` or `float()`.
- A small case study: a temperature converter with an entry, two buttons and a result label.

## Quick self-check
1. What is the difference between `pendown()` and `penup()` in Turtle? - `pendown` draws while moving; `penup` moves without drawing.
2. How are RGB colors represented? - As (red, green, blue) triples, each 0-255, or as equivalent hex codes.
3. Why must a `PhotoImage` be kept in a variable? - Otherwise it may be garbage-collected and the image disappears from the widget.
