# Concepts In Big Data Analytics (ADT302) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers R for data analytics: the language's key features, its data types and structures (vectors, factors, lists, arrays), data-frame filtering, and a complete data-manipulation program.

## Key features of R
R is open source, interpreted and vectorised, with a very large CRAN package ecosystem (dplyr, ggplot2, tidyr, caret). It has built-in statistical modelling, hypothesis tests and high-quality graphics, supports functional programming, and works with in-memory data structures. Its main structures are vector, factor, matrix/array, list and data frame.
**Past KTU question:** What are the key features of R programming for data analytics?

## Data types in R
Atomic types are numeric (double), integer, character, logical, complex and raw; factors represent categorical data with levels. `typeof()`, `class()` and `str()` inspect them. Unlike a matrix, a data frame allows a different type per column, which is why it is the standard tabular structure.
**Past KTU question:** Explain the different categories of attributes and data types in R.

## Lists and arrays
A list holds heterogeneous elements, possibly named, and is used for model objects, JSON-like data and function results; elements are accessed with `[[ ]]`. An array is a multi-dimensional vector of one type:

```r
a <- array(1:12, dim = c(2, 3, 2),
           dimnames = list(c("r1", "r2"), c("c1", "c2", "c3"), c("s1", "s2")))
```
**Past KTU question:** Write an R program to create an array, passing in a vector of values and a vector of dimensions. Also provide names for each dimension.
**Past KTU question:** Write about list data structure and its use cases.

## Data frames: filtering and missing values
`df[df$Sales > 100, ]` selects rows by condition, `subset(df, Region == "South")` does the same readably, and `df[, c("Name", "Sales")]` selects columns. Missing values: `is.na(df$Sales)` detects them, `df[!is.na(df$Sales), ]` keeps complete rows, `df$Sales[is.na(df$Sales)] <- 0` replaces them and `na.omit(df)` drops incomplete rows.
**Past KTU question:** Write about how filtering operations are performed in data frame. Create a filter to find the missing values in a data frame.

## Worked program: sales_data.csv
```r
sales <- read.csv("sales_data.csv")
sales$Region <- NULL                          # (i) delete a column
sales$Sales <- sales$Sales * 1.15              # (ii) 15% increment
top <- sales[which.max(sales$Sales), ]         # (iii) top performer
print(top)
sales <- sales[order(-sales$Sales), ]          # (iv) sort descending
write.csv(sales, "sales-out.csv", row.names = FALSE)  # (v) save
```
The same tasks can be written with dplyr: `mutate`, `select`, `slice_max` and `arrange(desc(Sales))`.
**Past KTU question:** Write an R program to read a dataset 'sales_data.csv' ... delete Region, increment Sales by 15%, print top performer, sort descending and save as 'sales-out.csv'.

## Quick self-check
1. How do you remove a column from a data frame in R? - Assign NULL to it: `df$col <- NULL`.
2. What does `which.max()` return? - The index of the maximum value.
3. Which R structure holds columns of different types? - A data frame.
