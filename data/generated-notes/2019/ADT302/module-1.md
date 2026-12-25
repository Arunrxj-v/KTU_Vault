# Concepts In Big Data Analytics (ADT302) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces big data analytics: what it is, how it differs from classical data analysis and reporting, the nature of data, basic attribute types, and the analytics life cycle. These foundations support the Hadoop, stream-mining and R topics in later modules.

## Data analysis vs data reporting
Data reporting summarises known facts into fixed tables, dashboards and KPIs generated from predefined queries. Data analysis goes further: it explores data, tests hypotheses and explains why a pattern appears. Reporting answers "what happened?", while analysis answers "why did it happen and what is likely next?". Analysis is iterative and exploratory; reporting is periodic and largely descriptive.
**Exam tip:** Report = facts presented; analyse = patterns discovered and explained.
**Past KTU question:** Identify the differences between data analysis and data reporting.

## Conventional data vs Big Data
Conventional data is usually structured, relational, moderate in size and processed in batches. Big data is characterised by the Vs: volume (terabytes to petabytes), velocity (fast generation and streaming), variety (text, images, logs, sensor data), veracity (noise and uncertainty) and value (insight extracted). Traditional databases scale up; big data systems scale out across commodity clusters.
**Past KTU question:** Compare conventional Data and Big Data.

## Nature of data
Data is a collection of recorded facts - numbers, text, images or signals. Its nature covers structure (structured, semi-structured such as XML/JSON, unstructured), granularity and quality. Intelligent data analysis applies statistics and machine learning to noisy, heterogeneous data to find valid, novel and useful patterns. It matters in big data because raw data is too large and messy for manual inspection.
**Past KTU question:** What is meant by Nature of data? Describe the role of Intelligent Data Analysis in handling Big Data.

## Attributes and data types
An attribute (field, variable) is a property of an object; an object (record) is a collection of attributes. Attribute types are nominal (categories, e.g. colour), ordinal (ordered categories, e.g. grade), interval (equal spacing, no true zero, e.g. temperature in °C) and ratio (true zero, e.g. height). In R these map to numeric, character, logical and factor types. Correct identification decides which statistics are meaningful.
**Past KTU question:** Explain the different categories of attributes and data types in R.

## Moments in statistical data analysis
Moments summarise distributions: the first moment is the mean (location), the second central moment is variance (spread), the third is skewness (asymmetry) and the fourth is kurtosis (tail heaviness). Higher moments expose outliers and shape problems that a simple mean hides, guiding cleaning and model choice.
**Past KTU question:** How do moments play a significant role in statistical data analysis?

## Big data analytics life cycle
Typical phases: business case evaluation → data identification → data acquisition and filtering → data extraction → data validation and cleaning → data aggregation and representation → data analysis → data visualization → utilisation of results. The cycle is iterative: insights feed new business questions and new data collection.
**Past KTU question:** Summarize Big data analytics life cycle.

## Quick self-check
1. Give one difference between data reporting and data analysis. - Reporting presents known facts; analysis discovers and explains patterns.
2. Name the five Vs of big data. - Volume, velocity, variety, veracity and value.
3. Which moment measures skewness? - The third central moment.
