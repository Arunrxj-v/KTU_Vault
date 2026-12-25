# Python For Machine Learning (CST283) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

The final module connects the pieces into an end-to-end workflow: building pipelines, tuning models, saving and serving them, and using ML responsibly. These practices turn notebook experiments into reusable software.

## scikit-learn Pipelines

**Definition:** A pipeline chains preprocessing steps and a final estimator into one object that is fitted and applied consistently.

- `Pipeline([('scaler', StandardScaler()), ('model', LogisticRegression())])` avoids leakage because transforms are fitted per training fold.
- `ColumnTransformer` applies different preprocessing to numeric and categorical columns.
- `GridSearchCV(estimator, param_grid, cv=5)` searches hyperparameters across cross-validation folds and exposes `best_params_` and `best_score_`.

**Exam tip:** Explain why a pipeline is safer than manual scaling before splitting - the leakage argument earns marks.

## Model Persistence and Deployment

- Save a trained model with `joblib.dump(model, 'model.pkl')` and load it with `joblib.load(...)`; save the preprocessing with the model (a pipeline).
- Deployment patterns: batch scoring, or an online inference API (Flask/FastAPI) that loads the model and returns predictions for JSON input.
- Production concerns: input validation, latency, versioning, monitoring for data drift, and periodic retraining.
- Reproducibility: pin library versions, set random seeds, and record data and hyperparameters.
- A/B testing compares the deployed model with a baseline in the real environment before full rollout, and model registries track versions.

**Exam tip:** Sketch the deployment flow: client → API → preprocessing → model → response, and mention monitoring.

## Ethics and Responsible ML

- Bias: models inherit biases from data, so evaluate fairness across groups.
- Privacy: minimize personal data, anonymize where possible, and follow data-protection norms.
- Explainability: interpretable models or methods like feature importance and SHAP help justify decisions.
- Sustainability: training large models consumes energy - prefer the simplest adequate model.
- Documenting limitations and intended use prevents downstream users from over-trusting predictions.
- Measure inference cost and energy use too: a smaller model may meet the accuracy target at lower cost.

**Exam tip:** Link each ethical issue to a concrete mitigation rather than listing generalities.

## Quick self-check

1. Why does a pipeline prevent data leakage? (Preprocessing is fitted inside each cross-validation split, only on training folds.)
2. How do you save and load a scikit-learn model? (`joblib.dump` / `joblib.load`.)
3. Give two production monitoring concerns for an ML model. (Data drift; prediction latency or errors.)

