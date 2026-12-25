# Programming In Python (CSL362) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module explores three ways Python programs produce visual output: terminal-based text graphics, Turtle graphics for simple 2D drawing, and graphical user interfaces built from widgets. It also introduces basic image processing with built-in functions and the event-driven style of programming that GUIs require.

## Terminal-based Programs and Simple Graphics
Before pixels, programs can draw with characters. A terminal-based program prints rows of symbols, using loops to control position and shape:
```python
for row in range(5):
    print('#' * (row + 1))
```
This prints a right triangle and demonstrates that graphics is ultimately just repeated output at chosen coordinates.

## Turtle Graphics
`turtle` is a graphics module in the standard library built on a "pen" that moves on a canvas.
- **Operations:** `forward(d)`, `backward(d)`, `right(a)`, `left(a)`, `penup()`, `pendown()`, `goto(x, y)`, `circle(r)`.
- **2D shapes:** draw squares, triangles and circles by repeating a move-and-turn pattern - a regular polygon has exterior angle `360/n`.
- **Colors and RGB:** `pencolor()` and `fillcolor()` accept color names or an RGB triple; screen colors combine red, green and blue in the 0-255 range (16.7 million combinations).
- **Case study:** drawing a house or a spiral by combining filled shapes.

**Exam tip:** The exterior angle of a regular n-sided polygon is `360/n`; a loop of `forward(s); right(360/n)` repeated n times draws it.

## Image Processing
An image is a 2D grid of pixels, each holding a color value.
- A grayscale image stores one intensity per pixel (commonly 0-255); a color image stores an RGB triple.
- With a library such as Pillow, inbuilt functions handle `open()`, `size`, `getpixel((x, y))`, `putpixel()`, `convert('L')` for grayscale, `resize()` and `save()`.
- A simple filter reads each pixel, transforms its value (e.g. inverts it as `255 - v` or thresholds it), and writes it back to a new image.
- Processing a full image is a double loop over rows and columns - a natural example of nested iteration.

## Graphical User Interfaces
GUIs are **event-driven**: instead of a script running top to bottom, the program sets up widgets and then waits for events (clicks, typing, window close), dispatching each to a handler.
- The main loop (`mainloop()` or `root.mainloop()`) keeps the window alive and routes events.
- Widgets are configured once; behaviour lives in callback functions.
- State is shared between callbacks through variables or widget values (`entry.get()`).

With `tkinter`, a minimal program is:
```python
from tkinter import *
root = Tk()
Label(root, text='Hello').pack()
root.mainloop()
```

## Widgets and a Simple GUI
- **Windows:** `Tk()` is the top-level window; `title()`, `geometry()` configure it.
- **Labels:** display static text or images (`Label(text=...)`).
- **Displaying images:** `PhotoImage(file='pic.png')` then a Label or Canvas with `image=`.
- **Input text entry:** `Entry` receives typed text; `get()` reads it.
- **Popup dialog boxes:** `messagebox.showinfo()` / `askyesno()` / `showerror()` present modal messages.
- **Command buttons:** `Button(text='OK', command=handler)` connects a click to a function.

**Case study:** a temperature converter with an `Entry`, a `Button` and a `Label` - the handler reads the entry, converts, and updates the label, showing the event → handler → state change cycle.

## Quick self-check
1. **What makes a GUI program event-driven?** - Control is driven by events such as clicks and keystrokes, each routed to a handler, rather than by linear script order.
2. **How do you draw a regular hexagon in Turtle?** - Repeat `forward(s); right(60)` six times.
3. **What does a grayscale pixel value represent?** - A single intensity in the range 0 (black) to 255 (white).
