# Programming in R (AIT362) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers getting data into and out of R and making it usable for analysis. It deals with file and database import, missing values, and the cleaning and transformation steps that precede any statistical work.

## Data Import and Export
R reads tabular data with `read.table()` and its wrappers, and writes it with the matching `write.*()` functions.
```r
df <- read.csv("data.csv", header = TRUE, na.strings = c("", "NA"))
write.csv(df, "clean.csv", row.names = FALSE)
```
- `read.table()` handles delimited text; `read.csv()` sets comma separation and a header.
- Useful arguments include `sep`, `header`, `na.strings`, `colClasses`, `skip` and `stringsAsFactors`.
- Excel files are read with `readxl::read_excel()`; other software formats use packages such as `haven` (SPSS, SAS, Stata) or `jsonlite`.
- Export functions mirror the import functions, and `file()` connections allow streaming.

**Exam tip:** Always inspect imported data with `str()` and `head()`; silent type coercion is a common error.

## Database Connections
R connects to databases through the DBI interface with a driver package such as RSQLite or RMySQL.
```r
con <- dbConnect(RSQLite::SQLite(), "shop.db")
orders <- dbGetQuery(con, "SELECT * FROM orders")
dbWriteTable(con, "clean_orders", orders)
dbDisconnect(con)
```
- `dbConnect`, `dbGetQuery`, `dbExecute`, `dbWriteTable` and `dbDisconnect` form the basic workflow.
- Filtering and aggregation in SQL reduces data transfer.
- Credentials should not be hard-coded in scripts.

**Exam tip:** A connection is a resource; close it even when an error occurs.

## Handling Missing Data
`NA` is a missing value placeholder that has a type, while `NULL` is the absence of an object and has length zero.
```r
mean(c(1, 2, NA), na.rm = TRUE)   # 1.5
is.na(c(1, NA)); complete.cases(df); na.omit(df)
```
- `NA` propagates through arithmetic; `NULL` disappears from vectors and can only be a list element.
- `is.na()` detects missing values; `na.rm = TRUE` removes them in calculations.
- `complete.cases()` and `na.omit()` work row-wise on data frames.
- Options include deletion, mean or median imputation, and model-based imputation.

**Exam tip:** `NA` and `NULL` are different; a vector cannot store `NULL` as an element.

## Data Cleaning and Preprocessing
Cleaning makes data consistent, complete and suitable for modelling.
- **Duplicates:** `duplicated(df)` flags repeated rows and `unique(df)` removes them.
- **Outliers:** detect with a boxplot and the 1.5 x IQR rule, or a z-score threshold; then verify, remove, cap or transform them.
- **Transformation and normalisation:** `log()`, `sqrt()`, `scale()` (z-score) and min-max scaling `(x - min)/(max - min)`.
- **Combining data sets:** `rbind()`, `cbind()` and `merge(x, y, by = "key")` for joins.
- **Binning:** `cut(x, breaks = c(0, 18, 60, 100))` creates age groups.
- **Subsets:** `subset(df, age > 18, select = c(name, age))` or logical indexing.
- **Summaries:** `summary()`, `table()`, `aggregate()`, `tapply()` and `dplyr::group_by() |> summarise()`.

**Exam tip:** Document every cleaning decision; the IQR rule is the standard univariate outlier test.

## Quick self-check
1. Which argument skips the first lines of a text file? — `skip`.
2. What does `merge()` do? — Joins two data frames on one or more key columns.
3. How do you compute a mean while ignoring missing values? — `mean(x, na.rm = TRUE)`.
