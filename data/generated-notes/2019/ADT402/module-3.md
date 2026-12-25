# Business Analytics (ADT402) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers data modelling with Tableau: extracting and preparing data, understanding file and data types, joining and blending sources, and building worksheets with calculations, filters, charts, exports, formatting and forecasting.

## Extracting data into Tableau
- **Design flow:** connect to data → prepare/transform → analyse visually → share/publish. Tableau separates the data source layer from worksheets so one source can feed many views.
- **File types:** `.twb` workbook (contains views and connection info, no data), `.twbx` packaged workbook (workbook plus data/extracts), `.tds` data-source definition, `.tdsx` packaged source, `.hyper` extract.
- **Data types:** string, integer, real/decimal, date, datetime, boolean, and geographic roles.
- **Data sources:** Excel, CSV, databases (SQL Server, MySQL, PostgreSQL), cloud warehouses, web data connectors, PDFs.
- **Data preparations:** cleaning, filtering, pivoting, splitting fields, changing types, renaming, hiding unused fields.

## Dimensions, measures and custom data views
- **Dimensions** are qualitative fields that slice data (category, region, date level); **measures** are numeric fields that are aggregated (sales, profit, quantity).
- Dragging a dimension to Rows/Columns creates headers; dragging a measure creates axes with an aggregation (SUM, AVG, COUNT, MIN, MAX).
- **Custom data view / custom SQL** lets the analyst write a query or define a view to shape data before analysis.
- **Extracting and editing data:** create an extract (`.hyper`) for speed and offline work; edit the underlying data source or extract filters when the source changes.
- **Transformation of variables:** calculated fields, grouping, binning, hierarchies, aliases and type conversion.

**Exam tip:** Know the distinction: dimensions define the level of detail, measures define the values. Mixing them up is the most common Tableau error.

## Joining and blending data
- **Joins** combine tables from the same connection: inner, left, right and full outer; the join key and cardinality (one-to-one, one-to-many) determine the result rows.
- **Relationships** keep tables logically connected without forcing a single flat table.
- **Union** stacks rows with the same structure; **blending** combines separate data sources at the view level using a common linking field (primary source + secondary source).
- Join mistakes duplicate or drop records - always validate row counts after joining.

## Tableau worksheets and calculations
- A **worksheet** is a single view (one chart); dashboards and stories assemble several views.
- **Calculations** include basic expressions (`[Sales] - [Cost]`), aggregate calculations (`SUM([Sales]) / COUNTD([Order ID])`), level-of-detail expressions and table calculations (running total, percent of total, rank).
- Calculated fields can be dimension or measure, and can be used in filters, colour, labels and tooltips.
- **Sort and filters:** manual/alphabetical/field sorts; filters on dimensions (categorical), measures (range), dates (relative/range), plus top-N and context filters. Context filters run before other filters, which changes results.

## Charts, export, formatting and forecasting
- **Working with charts:** bar, line, scatter, pie, heat map, treemap, box plot, bullet and map views; mark type (bar, line, square, circle, text) controls the visual.
- **Exporting visualisations:** image, PDF, PowerPoint, CSV of the underlying data, or publish to Tableau Server/Public.
- **Formatting:** number formats, fonts, colour palettes, axis ranges, labels, tooltips and dashboard layout.
- **Forecasting:** Tableau can add a forecast to a time axis using exponential smoothing; the user sets forecast length, aggregation and can view prediction intervals. Always check the forecast quality indicator and hold-out accuracy before trusting it.

**Exam tip:** For "which chart?" questions: compare values → bar; trend over time → line; relationship of two measures → scatter; composition → stacked bar/treemap.

## Quick self-check
1. What is the difference between `.twb` and `.twbx`? — `.twbx` is packaged and includes the data/extract; `.twb` does not.
2. Dimension vs measure? — Dimension slices/qualitative; measure is numeric and aggregated.
3. What does blending require? — A common linking field between two data sources.
