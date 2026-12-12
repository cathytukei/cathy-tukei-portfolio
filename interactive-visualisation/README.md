# Interactive Credit Risk Analysis Dashboard (D3.js & Agile Scrum)

**MSc Applied Data Science — Interactive Data Visualization Module (2026)**

**[Launch Live Interactive D3.js Dashboard](https://cathytukei.github.io/cathy-tukei-portfolio/interactive-visualisation/)**

## Overview
An interactive, browser-based visual analytics dashboard built with **D3.js** to help credit risk managers, loan approval officers, and financial analysts explore lending patterns and demographic risk across the Statlog German Credit dataset (N = 1,000 loan applicants). Developed iteratively across **13 Agile/Scrum sprints** (`PB-01` to `PB-21`), the solution combines a Python preprocessing pipeline (`german.data` → `german_data.json`), static Excel prototyping, and coordinated multi-view D3.js visualisations.

---

## Visual Encodings & Interactive Architecture
* **Stacked Bar Chart (Loan Purpose by Credit Risk):** Encodes application volume segmented by Good Credit (green) vs. Bad Credit (red) across borrowing categories (Radio/Television, New Car, Furniture/Equipment, Used Car, Business, Education, etc.).
* **Scatter Plot with Dynamic Regression (Age vs. Credit Amount):** Plots applicant age (19–75 years) against loan size (DM) with risk colour coding and an ordinary least squares linear regression trend line that dynamically recalculates whenever the user filters or locks a subgroup.
* **Coordinated Multi-View Interactivity:**
  * **Hover Brushing & Linking:** Hovering over a loan purpose dynamically highlights matching applicants on the scatter plot while fading unrelated points.
  * **Context-Rich Tooltips:** Displays exact counts and risk breakdowns on bar segments, plus applicant age, credit amount, risk status, and loan purpose on scatter points.
  * **Click-to-Lock Selection & Reset:** Locks a selected loan purpose for persistent inspection and recalculates the regression trend line until cleared via the Reset button.
  * **Demographic Dropdown Filter:** Filters both visualisations dynamically by applicant sex (`Male` / `Female` / `All`).

---

## Key Analytical Insights
* **High-Volume vs. High-Default Borrowing Categories:** Radio/Television, New Car, and Furniture/Equipment generate the largest application volumes, while New Car, Business, and Furniture/Equipment exhibit noticeably higher proportions of bad credit risk.
* **Age & Loan Size Distribution:** Applicant volume concentrates between ages 20 and 40 with most loans under 5,000 DM, while the regression trend line reveals a weak positive correlation between applicant age and credit amount across both risk groups.
* **Responsible Visual Design:** Incorporates ethical guardrails against demographic misinterpretation (correlation vs. causation) and emphasizes human-in-the-loop decision support.

---

## Agile / Scrum Sprint Progression (`Sprint_1` – `Sprint_13`)
* **Sprints 1–2 (Data Engineering & Prototyping):** Decoded UCI attribute codes (`A40`, etc.), extracted `sex` and `marital_status`, exported `german_data.json` in `german_data.ipynb`, and built baseline static charts in `german_data.xlsx`.
* **Sprints 3–6 (Core D3.js Encodings & Tutor Iteration):** Built SVG scales and axes (`Sprint_3.html`), added Good/Bad risk colour coding and legends (`Sprint_4.html`), and upgraded the bar chart to a stacked risk breakdown following Sprint 5 tutor review (`Sprint_6.html`).
* **Sprints 7–13 (Linked Interactivity & Analytical Controls):** Progressively engineered hover linking (`Sprint_7.html`), dual-chart tooltips (`Sprint_8.html`), static and dynamic regression trend lines (`Sprint_9.html`, `Sprint_10.html`), reference gridlines (`Sprint_11.html`), click-to-lock selection with Reset (`Sprint_12.html`), and sex dropdown filtering (`Sprint_13.html` / `index.html`).

---

## Tech Stack
* **Visualisation & Front-End:** D3.js, JavaScript (ES6), HTML5, CSS3
* **Data Wrangling & Prototyping:** Python (`pandas`), Jupyter Notebook, Microsoft Excel

---

## Repository Contents
* [`index.html`](./index.html) / [`Sprint_13.html`](./Sprint_13.html) — Final production interactive D3.js dashboard.
* `Sprint_3.html` – `Sprint_12.html` — Complete Agile sprint build history documenting iterative UI and analytical feature additions.
* [`german_data.ipynb`](./german_data.ipynb) — Python data cleaning, categorical decoding, demographic extraction, and JSON export pipeline.
* [`german_data.json`](./german_data.json), [`german_data.xlsx`](./german_data.xlsx), [`german.data`](./german.data) — Web-ready JSON dataset, Excel prototype workbook, and raw UCI dataset.
* [`project-overview.pdf`](./project-overview.pdf) — Technical project overview covering stakeholder framing, visual insights, and ethical/security considerations.
* [`scrum-workflow.pdf`](./scrum-workflow.pdf) — Full Agile Scrum documentation including the 21-item Product Backlog (`PB-01`–`PB-21`), Sprint Retrospectives, and 13 sprint logs.
