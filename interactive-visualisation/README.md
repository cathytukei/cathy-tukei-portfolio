# Interactive Credit Risk Analysis Dashboard (D3.js & Agile Scrum)

**MSc Applied Data Science — Interactive Data Visualization Module (2026)**

> **[Launch Live Interactive D3.js Dashboard](https://cathytukei.github.io/cathy-tukei-portfolio/interactive-visualisation/)**

## Overview
An interactive, browser-based visual analytics dashboard built with **D3.js** to help credit risk managers, loan approval officers, and financial analysts explore lending patterns and demographic risk across the **Statlog German Credit dataset** ($N = 1,000$ loan applicants)[cite: 12, 15]. Developed iteratively across **13 Agile/Scrum sprints** (`PB-01` to `PB-21`), the solution combines a Python preprocessing pipeline (`german.data` $\rightarrow$ `german_data.json`), static Excel prototyping, and coordinated multi-view D3.js visualisations[cite: 12, 15, 16, 17, 18, 19, 20].

---

## Visual Encodings & Interactive Architecture
* **Stacked Bar Chart (Loan Purpose by Credit Risk):** Encodes application volume segmented by **Good Credit** (green) vs. **Bad Credit** (red) across borrowing categories (`Radio/Television`, `New Car`, `Furniture/Equipment`, `Used Car`, `Business`, `Education`, etc.)[cite: 12, 13].
* **Scatter Plot with Dynamic Regression (Age vs. Credit Amount):** Plots applicant age (`19–75` years) against loan size (`DM`) with risk colour coding and an ordinary least squares **linear regression trend line** that dynamically recalculates whenever the user filters or locks a subgroup[cite: 12, 14, 26, 27].
* **Coordinated Multi-View Interactivity:**
  * **Hover Brushing & Linking:** Hovering over a loan purpose dynamically highlights matching applicants on the scatter plot while fading unrelated points[cite: 24].
  * **Context-Rich Tooltips:** Displays exact counts and risk breakdowns on bar segments, plus applicant age, credit amount, risk status, and loan purpose on scatter points[cite: 25].
  * **Click-to-Lock Selection & Reset:** Locks a selected loan purpose for persistent inspection and recalculates the regression trend line until cleared via the **Reset** button[cite: 12, 27, 29].
  * **Demographic Dropdown Filter:** Filters both visualisations dynamically by applicant **sex** (`Male` / `Female` / `All`)[cite: 12, 30].

---

## Key Analytical Insights
* **High-Volume vs. High-Default Borrowing Categories:** `Radio/Television`, `New Car`, and `Furniture/Equipment` generate the largest application volumes, while `New Car`, `Business`, and `Furniture/Equipment` exhibit noticeably higher proportions of bad credit risk[cite: 13].
* **Age & Loan Size Distribution:** Applicant volume concentrates between **ages 20 and 40** with most loans under **5,000 DM**, while the regression trend line reveals a **weak positive correlation** between applicant age and credit amount across both risk groups[cite: 13].
* **Responsible Visual Design:** Incorporates ethical guardrails against demographic misinterpretation (correlation vs. causation) and emphasizes human-in-the-loop decision support[cite: 14].

---

## Agile / Scrum Sprint Progression (`Sprint_1` – `Sprint_13`)
* **Sprints 1–2 (Data Engineering & Prototyping):** Decoded UCI attribute codes (`A40`, etc.), extracted `sex` and `marital_status`, exported [`german_data.json`](./german_data.json) in [`german_data.ipynb`](./german_data.ipynb), and built baseline static charts in [`german_data.xlsx`](./german_data.xlsx)[cite: 17, 18, 19].
* **Sprints 3–6 (Core D3.js Encodings & Tutor Iteration):** Built SVG scales and axes ([`Sprint_3.html`](./Sprint_3.html)), added Good/Bad risk colour coding and legends ([`Sprint_4.html`](./Sprint_4.html)), and upgraded the bar chart to a stacked risk breakdown following Sprint 5 tutor review ([`Sprint_6.html`](./Sprint_6.html))[cite: 20, 21, 22, 23].
* **Sprints 7–13 (Linked Interactivity & Analytical Controls):** Progressively engineered hover linking ([`Sprint_7.html`](./Sprint_7.html)), dual-chart tooltips ([`Sprint_8.html`](./Sprint_8.html)), static and dynamic regression trend lines ([`Sprint_9.html`](./Sprint_9.html), [`Sprint_10.html`](./Sprint_10.html)), reference gridlines ([`Sprint_11.html`](./Sprint_11.html)), click-to-lock selection with Reset ([`Sprint_12.html`](./Sprint_12.html)), and sex dropdown filtering ([`Sprint_13.html`](./Sprint_13.html) / [`index.html`](./index.html))[cite: 24, 25, 26, 27, 28, 29, 30].

---

## Tech Stack
* **Visualisation & Front-End:** D3.js, JavaScript (ES6), HTML5, CSS3[cite: 12]
* **Data Wrangling & Prototyping:** Python (`pandas`), Jupyter Notebook, Microsoft Excel[cite: 12, 15, 17]

---

## Repository Contents
* [`index.html`](./index.html) / [`Sprint_13.html`](./Sprint_13.html) — Final production interactive D3.js dashboard[cite: 30].
* `Sprint_3.html` – `Sprint_12.html` — Complete Agile sprint build history documenting iterative UI and analytical feature additions[cite: 20, 21, 23, 24, 25, 26, 27, 28, 29].
* [`german_data.ipynb`](./german_data.ipynb) — Python data cleaning, categorical decoding, demographic extraction, and JSON export pipeline[cite: 12, 17, 18].
* [`german_data.json`](./german_data.json), [`german_data.xlsx`](./german_data.xlsx), [`german.data`](./german.data) — Web-ready JSON dataset, Excel prototype workbook, and raw UCI dataset[cite: 17, 18, 19].
* [`project-overview.pdf`](./project-overview.pdf) — Technical project overview covering stakeholder framing, visual insights, and ethical/security considerations[cite: 12, 13, 14].
* [`scrum-workflow.pdf`](./scrum-workflow.pdf) — Full Agile Scrum documentation including the 21-item Product Backlog (`PB-01`–`PB-21`), Sprint Retrospectives, and 13 sprint logs[cite: 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30].
