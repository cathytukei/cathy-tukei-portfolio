# Interactive Credit Risk & Algorithmic Fairness Visualization (D3.js)

**MSc Applied Data Science — Interactive Data Visualization Module (2026)**

## Overview
An interactive, browser-based visual analytics dashboard built with **D3.js**, **HTML5**, **CSS3**, and **JavaScript** to explore credit risk patterns and demographic fairness across the **German Credit dataset** ($N = 1,000$ loan applicants). Developed iteratively across **13 Agile/Scrum sprints**, the project pairs Python data wrangling (`german.data` $\rightarrow$ `german_data.json`) with progressive interactive visual encodings.

---

## Development Workflow & Architecture
* **Data Wrangling Pipeline ([`german_data.ipynb`](./german_data.ipynb)):** Parses raw UCI Statlog records (`german.data`), decodes categorical attributes, extracts demographic features, and exports clean web-ready JSON ([`german_data.json`](./german_data.json)) and spreadsheet ([`german_data.xlsx`](./german_data.xlsx)) artifacts.
* **Agile Sprint Progression (`Sprint_3.html` – `Sprint_13.html`):** Documents iterative front-end engineering from foundational SVG scales and layouts through interactive filtering, linked views, tooltips, and polished visual hierarchy culminating in [`index.html`](./index.html) / [`Sprint_13.html`](./Sprint_13.html).
* **Documentation & Governance:** Full visual design rationale and Scrum sprint workflow documented in [`project-overview.pdf`](./project-overview.pdf) and [`scrum-workflow.pdf`](./scrum-workflow.pdf).

---

## Tech Stack
* **Visualization & Web:** D3.js, HTML5, CSS3, JavaScript (ES6)
* **Data Preparation:** Python (`pandas`, `NumPy`, `json`), Jupyter Notebook

---

## Repository Contents
* [`index.html`](./index.html) / [`Sprint_13.html`](./Sprint_13.html) — Final production interactive D3.js visualization dashboard.
* `Sprint_3.html` – `Sprint_12.html` — Iterative Agile sprint builds demonstrating progressive feature and visual refinements.
* [`german_data.ipynb`](./german_data.ipynb) — Python preprocessing notebook transforming raw credit data into structured JSON.
* [`german_data.json`](./german_data.json), [`german_data.xlsx`](./german_data.xlsx), [`german.data`](./german.data) — Processed JSON dataset powering the D3.js views alongside Excel and raw source files.
* [`project-overview.pdf`](./project-overview.pdf) — Technical design overview detailing visual encodings, interactivity design, and analytical insights.
* [`scrum-workflow.pdf`](./scrum-workflow.pdf) — Agile/Scrum sprint planning, backlog progression, and iterative delivery documentation.
