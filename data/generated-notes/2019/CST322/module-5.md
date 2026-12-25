# Data Analytics (CST322) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module looks at the tooling side of analytics, with a focus on R: its interfaces, importing and exporting data, data types, descriptive statistics, exploratory data analysis and statistical methods for evaluating results.

## Overview of Modern Data Analytic Tools
Tool categories: spreadsheets (Excel), statistical languages (R, Python with pandas), BI platforms (Tableau, Power BI), big-data engines (Spark, Hive) and notebook environments (Jupyter, RStudio). R is favoured for its statistical libraries and visualization; Python for general-purpose engineering; BI tools for dashboards.

## Introduction to R and Its Graphical User Interfaces
R is an open-source language and environment for statistical computing, distributed with the base system and extended by packages from CRAN. Popular GUIs:
- **RStudio** - console, script editor, environment pane and plots in one IDE.
- **R GUI** - the minimal built-in interface.
- **Jupyter** with an R kernel - notebook style.
Commands are entered at the console prompt `>`; assignment uses `<-` (or `=`): `x <- c(1, 2, 3)`.

## Data Import and Export
- CSV: `read.csv("file.csv")`, `write.csv(df, "out.csv")`.
- Text/tabular: `read.table()`, `read.delim()`.
- Excel: `readxl::read_excel()`.
- Databases: `DBI`/`RMySQL`/`RPostgres`.
- R objects: `save()`/`load()` or `saveRDS()`/`readRDS()`.
**Exam tip:** Know `read.csv` vs `read.table` defaults (header and separator) and how `write.csv` differs from `write.table`.

## Attribute and Data Types
Objects have a mode and a class. Core types: numeric (double), integer, character, logical, complex, factor (categorical, with levels), and list. Structures: vector (1-D, same type), matrix (2-D, same type), array (n-D), data frame (tabular, columns may differ in type), list (arbitrary components). Conversion uses `as.numeric()`, `as.factor()`, `as.data.frame()`; inspection uses `class()`, `str()`, `summary()`. Missing values are `NA` (with variants `NaN`, `Inf`).

## Descriptive Statistics
Built-in functions: `mean()`, `median()`, `sd()`, `var()`, `range()`, `quantile()`, `summary()` (min, quartiles, median, mean, max), `table()` for frequencies, `cor()` for correlation. Many need `na.rm = TRUE` when missing values are present.

## Exploratory Data Analysis
EDA summarises the data's main characteristics before formal modelling.
- **Visualization before analysis** - plots reveal outliers, skew and relationships that summary numbers hide.
- **Dirty data** - missing values, duplicates, inconsistent units, impossible values; must be cleaned first.
- **Single variable:** histogram, density plot, box plot, bar chart for factors.
- **Multiple variables:** scatter plots, correlation matrices, grouped box plots, mosaic plots.
- **Exploration versus presentation:** exploration is for the analyst (fast, many views); presentation is for the audience (polished, one clear message).
**Exam tip:** Distinguish a histogram (distribution of a numeric variable) from a bar chart (counts of categories).

## Statistical Methods for Evaluation
Use these to decide whether observed differences are real:
- **Hypothesis tests:** t-test (`t.test`), chi-square (`chisq.test`), ANOVA (`aov`).
- **Confidence intervals** for estimates.
- **Resampling:** bootstrap and cross-validation.
- **Effect size and assumptions:** significance is not the same as practical importance; check normality and independence before trusting a test.

## Quick self-check
1. How do you create a factor in R? - `as.factor(x)` (or `factor(x, levels = ...)`).
2. Why does `mean(x)` return NA for data with missing values? - The default `na.rm = FALSE` propagates NA; use `na.rm = TRUE`.
3. What is the difference between exploration and presentation graphics? - Exploration is quick, many-view analysis for yourself; presentation is a polished, single-message visual for an audience.
