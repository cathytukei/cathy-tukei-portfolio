# Recipe Site Traffic Prediction & Business KPI Optimization (Python)

**DataCamp Certified Data Scientist Practical Exam Submission (2025)**

## Overview
A commercial binary classification pipeline developed in **Python** (`pandas`, `numpy`, `scikit-learn`, `imbalanced-learn`, `matplotlib`, `seaborn`) to predict whether published recipes ($N = 947$) will generate **High** or **Low** website traffic. Aligned with a strict **80% Precision business KPI** to minimize homepage "false alarms" (low-traffic recipes promoted as high-traffic), the solution benchmarks **Logistic Regression** against a **Random Forest** classifier.

---

## Data Validation & Preprocessing Pipeline
* **Schema & Missing-Value Audit ($947 \times 8$):** Imputed 52 missing nutritional records (`calories`, `carbohydrate`, `sugar`, `protein`) with column medians to protect against right-skewed outliers.
* **Domain Standardization:** Consolidated `Chicken Breast` into `Chicken` to align the expected 10 recipe categories, stripped text annotations (`"as a snack"`) from `servings` to cast as clean integers (`1, 2, 4, 6`), and encoded 373 `NaN` traffic entries as `Low` alongside 574 `High` traffic recipes.
* **Leak-Free Modeling Workflow:** Applied stratified train/test partitioning, fitted `np.log1p` transformations and `StandardScaler` exclusively on training folds before transforming test data, one-hot encoded `category`, and applied **SMOTE** oversampling on the training set to address class imbalance.

---

## Model Evaluation & Business KPI Results
Evaluated against the business requirement of **$\ge 80\%$ Precision (High-Traffic Hit Rate)** on the holdout test set:

| Metric | Logistic Regression (Selected) | Random Forest |
| :--- | :---: | :---: |
| **Precision / High-Traffic Hit Rate (Target $\ge 80\%$)** | **81.8%** (`82%`) | 76.1% (`76%`) |
| **Overall Accuracy** | **73.0%** | 71.0% |
| **Recall (Sensitivity — High Class)** | 70.0% | **75.0%** |
| **F1-Score (High Class)** | **0.76** | 0.75 |
| **AUC-ROC** | **0.799** | 0.773 |
| **False Positives (Low-Traffic False Alarms)** | **18** | 27 |

* **Key Drivers:** Recipe category (`Beverages`, `Breakfast`, `Chicken`) and serving size (`4` servings) emerged as the strongest traffic predictors, with `Beverages` ranking as the top driver across both models.
* **Production Recommendation:** Recommended deploying **Logistic Regression**—which surpassed the 80% business threshold at **81.8% precision** and reduced homepage false alarms by **33%** compared to Random Forest (18 vs. 27 False Positives)—paired with a live **A/B test** against manual editorial selection and ongoing drift monitoring.

---

## Tech Stack
* **Language:** Python 3
* **Libraries:** `pandas`, `numpy`, `scikit-learn` (`LogisticRegression`, `RandomForestClassifier`, `StandardScaler`, `OneHotEncoder`), `imbalanced-learn` (`SMOTE`), `matplotlib`, `seaborn`

---

## Repository Contents
* [`recipe-traffic-prediction-report.pdf`](./recipe-traffic-prediction-report.pdf) — Complete DataCamp DataLab exam notebook report including column-by-column validation, univariate/bivariate EDA plots, confusion matrices, ROC curves, feature importance rankings, and commercial deployment recommendations.
