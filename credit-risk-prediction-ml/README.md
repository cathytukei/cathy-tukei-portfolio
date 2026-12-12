# Predicting Credit Risk Using Machine Learning: A Comparative Study

**MSc Applied Data Science — Machine Learning Module (2026)**

## Overview
Financial institutions must balance loan profitability against default exposure when evaluating credit applications. This study develops, benchmarks, and evaluates three supervised machine learning classifiers—**Logistic Regression**, **Random Forest**, and **Support Vector Machine (SVM)**—on the German Credit dataset (N = 1,000 loan applicants, 21 attributes) to predict good versus bad credit risk.

Because class imbalance (700 Good vs. 300 Bad risk applicants) can bias classifiers toward the majority class, model evaluation specifically prioritizes **recall for high-risk ("Bad") applicants** alongside overall accuracy and weighted F1-score.

---

## Methodology & Data Engineering
* **Feature Engineering & Cleaning:** Assigned domain-mapped attribute labels, decomposed the combined `sex_marital_status` variable into separate `gender` and simplified `marital_status` features, and verified zero missing values.
* **Preprocessing Pipeline:** Encoded ordinal and nominal categorical features via one-hot encoding, standardized continuous variables with `StandardScaler`, and applied an 80/20 stratified train–test split.
* **Imbalance Handling:** Trained all classifiers using balanced class weights to penalize missed high-risk defaults.

---

## Key Results & Model Comparison

| Model | Accuracy | Recall (Bad Risk) | Weighted F1-Score | Key Takeaway |
| :--- | :---: | :---: | :---: | :--- |
| **Logistic Regression** | 0.665 | 0.667 | 0.678 | Balanced baseline with strong coefficient interpretability. |
| **Random Forest** | 0.750 | 0.383 | 0.729 | Highest overall accuracy, but under-detected minority bad-risk cases. |
| **Support Vector Machine (SVM)** | 0.705 | **0.717** | 0.716 | Best sensitivity for flagging high-risk applicants to minimize default loss. |

* **Top Predictive Features (Random Forest Importance):** Financial behavior variables—led by `credit_amount`, `duration`, `age`, and `acct_status_no checking account`—substantially outweighed demographic attributes (`gender`, `marital_status`) in driving credit risk predictions.
* **Business Takeaway:** Selecting a model purely on headline accuracy (Random Forest at 75.0%) would miss over 61% of high-risk borrowers; margin-based SVM (71.7% bad-risk recall) aligns far better with institutional risk-mitigation objectives.

---

## Tech Stack
* **Language:** Python (Jupyter Notebook)
* **Libraries:** `pandas`, `NumPy`, `scikit-learn` (`LogisticRegression`, `RandomForestClassifier`, `SVC`, `StandardScaler`), `Matplotlib`, `Seaborn`

---

## Repository Contents
* [`credit-risk-ml-analysis.ipynb`](./credit-risk-ml-analysis.ipynb) — End-to-end exploratory data analysis, feature engineering, preprocessing pipeline, model training, and feature importance evaluation.
* [`credit-risk-report.pdf`](./credit-risk-report.pdf) — Complete technical report detailing EDA findings, methodology, performance trade-offs, and fairness/bias considerations.
* [`german.data`](./german.data) — German Credit dataset (1,000 instances, 21 attributes) used to run the analysis.
* [`presentation-slides.pdf`](./presentation-slides.pdf) — Executive presentation summarizing problem framing, model trade-offs, and business recommendations.
* [`presentation-walkthrough.mp4`](./presentation-walkthrough.mp4) — Recorded video walkthrough of the project and results.

---

## Presentation Walkthrough
https://github.com/cathytukei/cathy-tukei-portfolio/raw/main/credit-risk-prediction-ml/presentation-walkthrough.mp4
