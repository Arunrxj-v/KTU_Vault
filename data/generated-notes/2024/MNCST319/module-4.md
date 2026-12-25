# Python for Artificial Intelligence (MNCST319) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the data-processing half of the stack: Pandas for tabular data - Series, DataFrames, file input, extraction, grouping, aggregation and cleaning - and the first machine-learning workflow: preparing a CSV and predicting with scikit-learn regression.

## Pandas Series and DataFrame
```python
import pandas as pd
s = pd.Series([10, 20, 30], index=["a", "b", "c"])
df = pd.DataFrame({"name": ["A", "B"], "marks": [80, 90]})
```
- Series: a one-dimensional labelled array; DataFrame: a two-dimensional table with a row index and column labels.
- Selection: df["marks"] (Series), df[["name", "marks"]] (DataFrame), df.loc[label], df.iloc[position].

## Reading data from files
```python
df = pd.read_csv("auto.csv")
df = pd.read_excel("data.xlsx", sheet_name="Sheet1")
```
- Useful options: sep, header, usecols, na_values, index_col.
- Inspect with df.head(), df.tail(), df.info(), df.describe(), df.shape and df.dtypes.

## Extracting information from a DataFrame
- Filtering: `df[df["price"] > 10000]`; multiple conditions with & and | (keep parentheses).
- Column operations: create `df["new"] = df["a"] + df["b"]`; drop with df.drop(columns=[...]).
- Missing data: df.isna().sum(), dropna(), fillna(value or mean).
- Statistics: df["col"].mean(), max(), and idxmax() to find the index of the maximum.
```python
avg = df.groupby("company")["mileage"].mean()
top = df.loc[df["price"].idxmax()]
```

## Grouping and aggregation; data cleaning
- groupby splits the data by key, applies an aggregation (mean, sum, count, min, max) and combines:
```python
df.groupby("company").agg({"price": "mean", "mileage": "max"})
```
- Cleaning: remove duplicates with df.drop_duplicates(); fix types with astype; replace values with df.replace; strip strings; detect outliers with describe or boxplots; handle missing values deliberately.
- Rename columns, sort values and reset the index as needed.

## Simple regression: reading and preprocessing the data
```python
df = pd.read_csv("data.csv").dropna()
X = df[["x"]].values
y = df["y"].values
```
- Steps: load, handle missing values, select features and target, scale if needed, then split:
```python
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
```

## Prediction with scikit-learn
```python
from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print(model.coef_, model.intercept_)
pred6 = model.predict([[6]])
```
- The API is consistent: instantiate, fit, predict, score.
- Evaluate with mean_squared_error or r2_score on the test data.
- Simple linear regression fits y = b₀ + b₁x by least squares - the same formula as in statistics.
- **Exam tip:** Always clean and scale before fitting, and keep the test set untouched until evaluation.

## Quick self-check
1. Difference between a Series and a DataFrame? - A Series is 1-D labelled data; a DataFrame is a 2-D table of Series columns.
2. How do you read a CSV into a DataFrame? - `pd.read_csv("file.csv")`.
3. Which calls train and use a scikit-learn model? - `model.fit(X, y)` then `model.predict(X_new)` (after constructing the model), with `model.score(X, y)` for evaluation.
