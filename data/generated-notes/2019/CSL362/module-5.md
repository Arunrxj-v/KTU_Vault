# Programming In Python (CSL362) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies Python to practical data work: interacting with the operating system, numerical computing with NumPy, plotting with Matplotlib, reading and processing CSV data with Pandas, and finally exposing a small service with Flask. It ties the language features of earlier modules to the libraries used in real projects.

## The os and sys Modules
- **`os`** interfaces with the operating system: `os.getcwd()`, `os.listdir()`, `os.mkdir()`, `os.remove()`, `os.path.join()`, `os.environ`.
- **`sys`** interfaces with the interpreter: `sys.argv` (command-line arguments), `sys.path` (module search path), `sys.exit()`, `sys.version`.
- Together they let scripts take parameters, walk directories and terminate with a status code - the glue for automation.

## NumPy Basics
NumPy provides the `ndarray`, a homogeneous multidimensional array that supports fast vectorised operations.
- **Creating arrays:** `np.array([1, 2, 3])`, `np.zeros((2, 3))`, `np.ones()`, `np.arange(0, 10, 2)`, `np.linspace(0, 1, 5)`.
- **Arithmetic:** operations apply element-wise - `a + b`, `a * 2`, `np.sqrt(a)` - without explicit loops.
- **Slicing:** `a[1:4]`, `m[0, :]` (row), `m[:, 1]` (column), boolean masks `a[a > 2]`.
- **Matrix operations:** `m.T`, `m @ n` (matrix product), `np.dot()`, `np.linalg.inv()`, `np.linalg.det()`.
- **Random numbers:** `np.random.rand(3)` uniform, `np.random.randn()` normal, `np.random.randint(low, high, size)`; seeds make results reproducible.

**Exam tip:** Element-wise vs matrix multiplication is a classic question - `*` is element-wise, `@` or `np.dot` is the matrix product.

## Plotting and Visualization
Matplotlib is the standard plotting library.
- `import matplotlib.pyplot as plt`
- **Basic plot:** `plt.plot(x, y)` for lines, `plt.scatter`, `plt.bar`, `plt.hist`.
- **Ticks:** `plt.xticks()`, `plt.yticks()` control tick positions and labels.
- **Labels and titles:** `plt.xlabel()`, `plt.ylabel()`, `plt.title()`.
- **Legends:** `plt.legend()` labels each plotted series.
- `plt.show()` displays, `plt.savefig()` writes the figure to a file.

## Working with CSV Files
CSV stores tabular data as comma-separated lines. The standard `csv` module reads and writes it:
```python
import csv
with open('data.csv') as f:
    for row in csv.reader(f):
        print(row)
```
`csv.DictReader` maps each line to a dictionary keyed by the header row; `csv.writer` writes rows back.

## Pandas
Pandas adds labelled tables (`DataFrame`) and 1-D series (`Series`).
- **Reading:** `pd.read_csv('data.csv')` loads a file into a DataFrame.
- **Manipulating:** select columns `df['col']`, filter `df[df['x'] > 10]`, add columns `df['y'] = df['x'] * 2`, `df.drop()`, `df.rename()`.
- **Processing:** `df.head()`, `df.describe()`, `df.groupby('k').mean()`, `df.sort_values()`, handle missing data with `fillna()`/`dropna()`.

## Introduction to Microservices Using Flask
A **microservice** is a small, independently deployable service with a narrow responsibility, usually communicating over HTTP. Flask is a minimal Python web framework:
```python
from flask import Flask, jsonify
app = Flask(__name__)
@app.route('/hello/<name>')
def hello(name):
    return jsonify({'message': f'Hello {name}'})
if __name__ == '__main__':
    app.run()
```
- `@app.route` maps a URL to a function (a route handler).
- JSON responses (`jsonify`) make the service easy to consume from other programs.
- Many small services can be composed instead of one large application - the microservice idea.

## Quick self-check
1. **What does `sys.argv` contain?** - The command-line arguments passed to the script, with the script name first.
2. **Difference between `*` and `@` on NumPy matrices?** - `*` multiplies element-wise; `@` performs the matrix product.
3. **Which Pandas call summarises numeric columns?** - `df.describe()`.
