# Healthcare Business Intelligence: Hospital Readmission & Outcomes Analysis (Power BI)

**MSc Applied Data Science — Big Data & Business Intelligence Module (2026)**

## Overview
An end-to-end **Power BI** Business Intelligence solution analyzing **101,766 hospital encounters** across **130 US hospitals (1999–2008)** for diabetic patients. Engineered with **Power Query** ETL transformations and a normalized **Star Schema** data model, the dashboard surfaces clinical and operational readmission drivers to support targeted discharge planning and post-discharge follow-up.

---

## Data Engineering & Star Schema Architecture
* **Power Query ETL & Cardinality Reduction:** Streamlined the raw 50-column dataset down to 8 core analytical attributes (`encounter_id`, `patient_nbr`, `diag_1`, `readmitted`, `age`, `gender`, `race`, `time_in_hospital`), excluding high-missingness fields such as `weight` (96% missing) and standardizing `?` placeholders to `Unknown`.
* **30-Day Readmission Target Encoding:** Mapped categorical `readmitted` statuses (`<30`, `>30`, `NO`) into a binary `Readmission` indicator (`1` for `<30` days; `0` otherwise) aligned with clinical discharge-quality benchmarks (Strack et al., 2014).
* **ICD-9 Clinical Diagnosis Grouping:** Parsed alphanumeric primary diagnosis codes (`diag_1`, handling non-numeric entries cleanly) into structured clinical categories (`Circulatory`, `Diabetes`, `Respiratory`, `Digestive`, `Injury`, `Musculoskeletal`, `Genitourinary`, `Neoplasms`, and `Other/Unknown`).
* **Normalized Star Schema:** Modeled `Fact_Table` (encounter-level metrics) connected via single-direction many-to-one relationships to `Dim_Patients` (`patient_nbr`, `age`, `gender`, `race`) and `Dim_Diagnosis` (`diag_1`, `Primary_Diagnosis`) for fast query execution.

---

## Enterprise Microsoft BI Stack Alignment (SSIS / SSAS / SSRS)
While implemented in Power BI Desktop, this solution is architected using the same dimensional design patterns as the enterprise Microsoft SQL Server Business Intelligence stack:

* **Data Integration & ETL (SSIS Equivalent):** Automated multi-step ingestion, ICD-9 diagnostic grouping, and data cleansing implemented in Power Query (M), structured for reproducible batch ETL staging workflows.
* **Semantic & Analytical Modeling (SSAS Equivalent):** Star Schema dimensional modeling (`Fact_Table` linked to conformed clinical and demographic dimension tables) paired with DAX calculated measures, mirroring **SSAS Tabular** semantic layer design.
* **Operational & Executive Reporting (SSRS Equivalent):** Parameterized drill-down visuals and standardized clinical/operational summary reports designed for non-technical healthcare stakeholders.

---

## Key Analytical Findings & Clinical Recommendations
* **Overall 30-Day Readmission Baseline:** Identified an **11.16%** overall 30-day readmission rate across encounters, evenly balanced across female (**11.24%**) and male (**11.06%**) patients.
* **Primary Drivers via Decomposition Tree:** Diagnosis category emerged as a stronger predictor of readmission than patient demographics alone, with complex/heterogeneous cases (`Other/Unknown`) exhibiting the highest readmission rate (**16.11%**), followed by `Circulatory` (**11.76%**) and `Diabetes` (**11.04%**).
* **Volume-Outcome Relationship:** High-volume diagnostic pathways (such as `Circulatory`, approaching 50K encounters) showed lower readmission rates due to standardized care pathways, whereas lower-volume, multi-morbidity categories carried elevated post-discharge risk.
* **Actionable Interventions:** Recommended targeted 48-hour post-discharge telehealth follow-ups, multidisciplinary discharge protocols for complex/non-standard diagnoses, and risk stratification combining diagnosis group with patient age bands.

---

## Tech Stack
* **BI & Data Modeling:** Microsoft Power BI Desktop, Power Query (M), Star Schema Dimensional Modeling, DAX
* **Enterprise BI Architecture Concepts:** SQL Server Integration Services (SSIS), SQL Server Analysis Services (SSAS Tabular), SQL Server Reporting Services (SSRS)
* **Domain Standards:** ICD-9 Clinical Diagnosis Taxonomy

---

## Repository Contents
* [`diabetes-readmission-dashboard.pbix`](./diabetes-readmission-dashboard.pbix) — Interactive Power BI report file containing the Power Query ETL steps, Star Schema relationships, Decomposition Tree, and KPI visuals (3.7 MB).
* [`technical-and-executive-report.pdf`](./technical-and-executive-report.pdf) — Combined Technical Implementation Report (ETL, ICD-9 mapping, Star Schema architecture) and Executive BI Summary (readmission drivers and clinical recommendations).
* [`diabetic_data.csv`](./diabetic_data.csv) — Source 130-US Hospitals Diabetes encounter dataset (101,766 × 50, 18 MB).
