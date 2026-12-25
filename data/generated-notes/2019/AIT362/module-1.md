# Programming in R (AIT362) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the R environment and the core data structures on which everything else in R is built. It then covers control flow and functions, the tools that turn R from an interactive calculator into a programming language.

## The R Environment and Interfaces
R is an interpreted language and environment for statistical computing and graphics. The environment consists of the console (command line interface), a workspace that holds objects, and the ability to run scripts non-interactively through batch processing.
- The console is read-eval-print: an expression is evaluated and its result printed; `source("file.R")` runs a saved script.
- Batch processing (`Rscript file.R` or `R CMD BATCH file.R`) runs code without a GUI, which suits long jobs and scheduling.
- `?topic` opens help, `ls()` lists workspace objects, and `sessionInfo()` records versions.

**Exam tip:** Distinguish interactive console use from batch execution; batch mode needs no graphical interface.

## R Packages
A package bundles functions, data, documentation and tests. Packages are installed once but must be loaded in each session.
```r
install.packages("ggplot2")   # download once
library(ggplot2)             # attach for this session
```
- `library()` attaches a package; `require()` is similar but returns `FALSE` instead of an error on failure.
- Common sources are CRAN, Bioconductor and GitHub.
- `search()` shows attached packages and `packageVersion()` reports versions.

**Exam tip:** `install.packages` downloads and installs; `library` loads. Do not interchange them.

## Basic Data Types
The fundamental unit is the vector, and a vector holds values of a single type (logical, integer, double, character or complex).
- `c()` creates vectors; indexing starts at 1, and a negative index drops elements.
- `list()` holds heterogeneous elements; `[[ ]]` extracts one element while `[ ]` returns a sub-list.
- `matrix()` is a two-dimensional array of one type, `array()` allows more dimensions, and `data.frame()` is a table whose columns may have different types.
```r
x <- c(10, 20, 30)
df <- data.frame(id = 1:3, name = c("a", "b", "c"))
df$name
df[df$id > 1, ]
```
- `class()`, `typeof()` and `str()` inspect objects; `as.numeric()` and similar functions coerce.

**Exam tip:** A data frame is a list of equal-length vectors; a matrix is homogeneous.

## Control Statements
- `if (cond) expr else expr2` branches; the vectorised form is `ifelse(test, yes, no)`.
- `switch(x, case1 = ..., case2 = ...)` selects by name or position.
- `for (i in seq) ...` iterates over a sequence; `while (cond) ...` repeats while a condition holds; `repeat` loops until `break`.
```r
for (i in 1:3) if (i %% 2 == 0) print(i)
```
- `next` skips an iteration and `break` exits a loop.
- Loops are often replaced by vectorised operations or the `apply` family.

**Exam tip:** `ifelse` is vectorised, whereas `if` expects a single logical value.

## Functions
Functions are objects created with `function(arguments) body`.
```r
add <- function(a, b = 1) {
  s <- a + b
  return(s)
}
add(5, 2)   # 7
```
- Arguments match by name, position and partial matching; `...` passes extra arguments.
- R uses lexical scoping: a function searches its own environment, then the enclosing environment, then the search path.
- The last evaluated expression is returned even without `return()`.
- `<<-` assigns in an enclosing scope and should be used sparingly.

**Exam tip:** Know local versus global variables, and that arguments are copied on modification (copy-on-modify).

## Quick self-check
1. Which function loads an installed package into a session? — `library()` (or `require()`).
2. What does `df[[1]]` return for a data frame? — The first column as a vector.
3. What scoping rule do R functions follow? — Lexical scoping: own environment, then enclosing environment, then the search path.
