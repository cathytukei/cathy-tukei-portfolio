# A Comparative Evaluation of Explainable AI Methods in Clinical Decision Support

**MSc Applied Data Science Dissertation | Teesside University (2026)**
*Prepared for submission to Artificial Intelligence in Medicine*

## Overview
High-performing machine learning models often function as opaque "black boxes," creating barriers to clinical trust, regulatory accountability, and safe deployment in healthcare. This study systematically evaluates and compares two post-hoc Explainable AI (XAI) frameworks—**SHAP** (SHapley Additive exPlanations) and **Anchor**—applied to an **XGBoost** classifier for breast cancer diagnosis using the **Wisconsin Breast Cancer Diagnostic (WBCD)** dataset (N = 569, 30 nuclear morphology features).

Rather than treating explanation generation as self-sufficient, this research evaluates explanation quality across four complementary dimensions: **fidelity-related model agreement**, **prediction-preserving stability**, **sparsity**, and **clinical error analysis**.

---

## Key Empirical Findings

### 1. Predictive Performance (Hold-Out Test Set, n = 114)
Both models were tuned via 5-fold stratified cross-validation prioritizing malignant recall to minimize clinically critical false-negative diagnoses. Notably, the inherently interpretable Logistic Regression baseline outperformed XGBoost on point estimates—reinforcing Rudin's (2019) principle that model complexity must be justified empirically rather than assumed.

| Metric | Logistic Regression (Optimised) | XGBoost (Optimised) |
| :--- | :---: | :---: |
| **Accuracy** | 0.9912 | 0.9649 |
| **Malignant Recall (Sensitivity)** | 0.9762 (95% CI: 0.9210–1.0000) | 0.9048 (95% CI: 0.8056–0.9796) |
| **Precision** | 1.0000 | 1.0000 |
| **Specificity** | 1.0000 | 1.0000 |
| **Negative Predictive Value (NPV)** | 0.9863 | 0.9474 |
| **F1-Score** | 0.9880 | 0.9500 |
| **ROC–AUC** | 0.9977 | 0.9921 |
| **Confusion Matrix (TN / FP / FN / TP)** | 72 / 0 / 1 / 41 | 72 / 0 / 4 / 38 |

### 2. Global Feature Attribution (SHAP)
Across the independent test set, XGBoost predictions were driven by multiple morphological nuclear characteristics rather than a single dominant variable:
* **Top Global Drivers (`mean(|SHAP|)`):** `concave_points_worst` (0.6652), `area_se` (0.6618), `texture_worst` (0.6540), `concave_points_mean` (0.6236), and `perimeter_worst` (0.51).

### 3. Fidelity, Stability & Sparsity Trade-Offs (n = 40 Balanced Test Sample)
Across 800 prediction-preserving Gaussian perturbations (5% feature SD), XGBoost maintained 100% prediction robustness (1.0000), allowing explanation stability to be isolated from class-flipping effects:

| Evaluation Dimension | SHAP (TreeSHAP) | Anchor (Precision Threshold = 0.95) |
| :--- | :---: | :---: |
| **Fidelity-Related Measure** | Mean reconstruction error: 6.33 × 10⁻⁷ | Mean local-rule precision: 0.9957 (mean coverage: 0.3692) |
| **Stability Under Perturbation** | Cosine similarity: 0.9863 \| Spearman ρ: 0.9894 \| Top-5 overlap: 0.9518 | Feature-set Jaccard similarity: 0.3243 \| Exact-rule match: 0.0550 |
| **Sparsity (Complexity)** | 13.68 features (median: 14) for 90% cumulative attribution | 2.12 rule conditions (median: 2) per local rule |

* **Key Takeaway:** High local fidelity does not guarantee structural stability. SHAP delivered comprehensive, attribution-stable explanations across perturbations, whereas Anchor produced ultra-concise, high-precision IF–THEN rules that varied substantially in rule composition when inputs were slightly perturbed.

### 4. Clinical Error Analysis (False Negatives)
Audit of the 4 XGBoost false-negative malignant cases (source rows 5, 73, 205, 385) demonstrated that misclassifications were not driven by an absence of malignant signal:
* **Competing Signals:** SHAP exposed strong malignant-driving attributions (e.g., `concave_points_worst` +1.037 and `concave_points_mean` +0.798 in row 5) overridden by benign-driving features (`texture_worst`, `texture_mean`, `area_se`, and `perimeter_worst`, each appearing in the top 5 benign drivers in 3 of 4 false negatives).
* **Rule Auditing:** Anchor isolated compact local conditions (precision 0.9533–1.0000) defining the exact decision regions where XGBoost retained the false-negative classification.

---

## Tech Stack & Reproducibility
* **Environment:** Python 3.12.7, Jupyter Notebook (`random_state=42` across splits, hyperparameter tuning, and Anchor sampling)
* **Libraries:** `scikit-learn` 1.5.2, `xgboost` 3.2.0, `shap` 0.52.0, `alibi` 0.5.5, `pandas` 2.2.3, `numpy` 2.0.2, `matplotlib`

---

## Repository Contents
* [`breast-cancer-xai-analysis.ipynb`](./breast-cancer-xai-analysis.ipynb) — Full reproducible pipeline: preprocessing, 5-fold CV hyperparameter optimization, 2,000-resample bootstrap CIs, TreeSHAP & Anchor generation, perturbation stability experiments, and false-negative error auditing.
* [`wdbc.data`](./wdbc.data) — Wisconsin Breast Cancer Diagnostic (WBCD) dataset (569 instances, 30 nuclear morphology features) used to run the analysis.
* [`wdbc.names`](./wdbc.names) — UCI attribute documentation and dataset metadata for `wdbc.data`.
* [`dissertation-report.pdf`](./dissertation-report.pdf) — Complete MSc dissertation manuscript formatted for *Artificial Intelligence in Medicine*.
* [`presentation-slides.pdf`](./presentation-slides.pdf) — Executive research defense slide deck.
* [`presentation-walkthrough.mp4`](./presentation-walkthrough.mp4) — Recorded video walkthrough of methodology, results, and clinical implications.

---

## Presentation Walkthrough
https://github.com/cathytukei/cathy-tukei-portfolio/raw/main/breast-cancer-xai-dissertation/presentation-walkthrough.mp4
