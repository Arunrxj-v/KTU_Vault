# Introduction to Artificial Intelligence and Data Science (GNEST305) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces data science as a discipline - what it offers, how statistics and machine learning fit into it, the end-to-end process from question to deployment - and situates it in the world of big data.

## Basics of data science and its benefits
Data science extracts knowledge and actionable insight from data, combining statistics, machine learning, computing, domain expertise and communication.
- Benefits: evidence-based decisions, automation, personalisation, predictive maintenance, fraud detection, scientific discovery and better products.
- The data scientist's role spans collection, cleaning, analysis, modelling, visualisation and communication.
- Data types: structured (tables), semi-structured (JSON, logs) and unstructured (text, images, audio).

## Use of statistics and machine learning in data science
- Statistics provides inference: estimation, hypothesis tests, confidence intervals and experimental design - it answers "is the observed effect real?"
- Machine learning provides prediction and pattern discovery: supervised models, clustering and deep learning - it optimises predictive performance on new data.
- The two share probability theory; the difference is emphasis (inference about parameters versus generalisation of predictions).
- Visualisation tools (Tableau, Power BI, R, Python) support exploration and communication; ML implementations use Python, MATLAB or R.

## Data science process
A typical lifecycle:
1. Understand the problem and frame it as a question.
2. Acquire data (databases, APIs, files, sensors, the web).
3. Clean and prepare (missing values, outliers, duplicates, encoding, scaling).
4. Explore (EDA): summaries, distributions, correlations, plots.
5. Model: choose methods, train, tune, validate.
6. Evaluate on held-out data with suitable metrics (accuracy, precision/recall, RMSE).
7. Communicate and deploy; monitor and iterate.
The process is iterative rather than linear: insight at one stage often sends you back to an earlier one.

## Applications of machine learning in data science
- Classification: spam detection, medical diagnosis, sentiment analysis.
- Regression: price forecasting, demand prediction.
- Clustering: customer segmentation, document grouping.
- Recommendation: collaborative filtering.
- Anomaly detection: fraud, network intrusions.
- NLP and computer vision: translation, chatbots, image classification.
- Time series: sales and traffic forecasting.

## Modelling process
1. Define the target and success metric.
2. Split the data into training, validation and test sets (stratify when classes are imbalanced).
3. Establish a baseline (majority class or mean predictor).
4. Select and train candidate models.
5. Tune hyperparameters on validation data (grid or random search, cross-validation).
6. Evaluate on the untouched test set and inspect learning curves.
7. Diagnose bias versus variance: high bias means underfitting (more features, a more complex model); high variance means overfitting (more data, regularisation, a simpler model).
8. Interpret, document, deploy and monitor drift.
Leakage - using test information during preprocessing or fitting - is a common fatal error; pipelines prevent it.

## Big data and data science
- The 3 Vs: Volume, Velocity and Variety (often extended with Veracity and Value).
- Traditional tools fail at scale; the ecosystem includes distributed storage (HDFS, S3), distributed computing (Spark, MapReduce), streaming (Kafka), NoSQL databases and cloud platforms.
- Big data enables data science at scale but raises privacy, bias, governance and cost issues; data cleaning often dominates the effort.
- Demonstrations: dashboards in Tableau or Power BI, exploratory plots in R or Python, and a scikit-learn pipeline for a classification or regression task.

## Quick self-check
1. List the 3 Vs of big data. - Volume, velocity, variety.
2. What is the difference between the validation and test sets? - Validation is used for tuning; the test set gives the final unbiased estimate.
3. What error does data leakage cause in evaluation? - Overly optimistic performance that does not generalise.
