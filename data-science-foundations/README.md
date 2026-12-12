# Comparative Classification of Titanic Survival Outcomes (R & Tidyverse)

**MSc Applied Data Science — Data Science Foundations Module (2026)**

## Overview
An end-to-end statistical machine learning pipeline built in **R** (`tidyverse`, `caret`, `randomForest`, `pROC`, `ggplot2`) evaluating **Logistic Regression** against a **500-tree Random Forest** classifier on the **Titanic Extended dataset** (N = 1,309 passengers, 21 variables). Designed around a **precision-first KPI (80% target)** to minimize False Positive survival predictions, the study investigates domain-informed feature engineering, leakage prevention, class upsampling, and target-imputation trade-offs.

---

## Feature Engineering & Leakage Prevention
* **Strict Data Leakage & Collinearity Filtering:** Excluded post-outcome variables (`Lifeboat`, `Body`) to prevent target leakage, dropped high-cardinality identifiers (`PassengerId`, `WikiId`, `Name`, `Ticket`), and removed redundant/sparse fields (`Class`, `Boarded`, `Cabin`, `Hometown`, `Destination`), retaining 9 core predictors.
* **Cross-Source Age Recovery (`Age_final`):** Supplemented 263 missing `Age` values using Wikipedia passenger records (`Age_wiki`), recovering 256 ages before applying median imputation to the remaining 7 rows.
* **Skewness Normalization (`Fare_log`):** Applied a `log(Fare + 1)` transformation to stabilize right-skewed ticket prices and prevent high-leverage outliers from distorting linear coefficients.
* **Domain Categorical Binning:** Discretized `SibSp` (`Solo`, `SmallGroup`, `LargeGroup`) and `Parch` (`Solo`, `SmallFamily`, `LargeFamily`) to capture non-linear family unit dynamics.
* **Stratified Partitioning & Upsampling:** Split data 80/20 via stratified sampling (`set.seed(123)`) and applied random minority-class upsampling on the training set following mode imputation of 418 unlabeled survival records.

---

## Model Evaluation & Key Findings
Evaluated on the unseen 20% test set (n = 261):

| Metric | Logistic Regression | Random Forest (500 Trees) |
| :--- | :---: | :---: |
| **Precision (KPI — Target 80%)** | 49.11% | **52.22%** |
| **Overall Accuracy** | 63.36% | **67.56%** |
| **Recall (Sensitivity)** | **67.07%** | 57.32% |
| **AUC-ROC** | 0.7989 | **0.8055** |
| **False Positives (FP)** | 57 | **43** |

* **Non-Linear Wealth & Demographic Interactions:** Both models ranked `Sex` and `Age_final` among the strongest predictors, while Random Forest placed top importance on `Fare_log` (Mean Decrease Gini), capturing non-linear socio-economic survival patterns and cutting False Positives from 57 to 43.
* **Critical Error & Methodology Analysis:** Neither classifier met the strict 80% precision threshold at the default 0.50 probability cutoff, revealing how mode imputation of 418 missing `Survived` labels introduced majority-class label noise. Recommended next steps include raising the decision threshold (0.75–0.80), treating unlabeled records as an external holdout set rather than imputing labels, and modeling `Age × Pclass` interactions.

---

## Tech Stack
* **Language:** R
* **Libraries & Reporting:** `tidyverse`, `caret`, `randomForest`, `pROC`, `ggplot2`, `patchwork`, `broom`, R Markdown (`knitr`)

---

## Repository Contents
* [`titanic.Rmd`](./titanic.Rmd) — Complete reproducible R Markdown pipeline covering EDA, feature engineering, upsampling, model training, ROC curves, and confusion matrices.
* [`titanic.html`](./titanic.html) — Rendered HTML R Markdown report with embedded `ggplot2` visualizations and statistical outputs.
* [`titanic-survival-report.pdf`](./titanic-survival-report.pdf) — Full academic technical report detailing literature framing, feature engineering rationale, confusion matrices, and threshold-tuning recommendations.
* [`full.csv`](./full.csv) — Titanic Extended dataset (1,309 × 21).
* [`presentation-walkthrough.mp4`](./presentation-walkthrough.mp4) — Recorded video presentation walking through the R workflow, visual diagnostics, and model evaluation.

---

## Presentation Walkthrough
https://github.com/cathytukei/cathy-tukei-portfolio/raw/main/data-science-foundations/presentation-walkthrough.mp4
