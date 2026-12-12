# Weather & Climate API Analytics Pipeline (Python, SQLite3 & Open-Meteo)

**MSc Applied Data Science — Software for Digital Innovation Module (2026)**

## Overview
A modular, command-line Python data engineering and visual analytics application that ingests historical meteorological records from the **Open-Meteo Web API**, persists relational data in **SQLite3**, and generates **10 multi-series climate visualizations** with **Matplotlib**[cite: 31]. Engineered around object-oriented encapsulation, defensive SQL security, and functional chart generation, the application demonstrates production software fundamentals for analytical pipelines[cite: 31].

---

## System Architecture & Engineering Design
* **CLI Orchestration ([`main.py`](./main.py)):** Built with Python's `argparse` module to provide structured command-line execution modes (e.g., querying/reporting vs. live API ingestion)[cite: 31].
* **Object-Oriented Database Layer ([`weather_data.py`](./weather_data.py)):** Encapsulates all SQLite3 operations inside a `WeatherDatabase` class implementing Python's **Context Manager protocol** (`__enter__` / `__exit__`) for deterministic connection cleanup, paired with `sqlite3.Row` dictionary-style column access and **parameterized queries** (`?` placeholders) to prevent SQL injection[cite: 31].
* **Automated REST API Ingestion ([`api_updater.py`](./api_updater.py)):** Fetches historical weather observations from the **Open-Meteo API** via `requests`, validates JSON response schemas, batches records using native lists and immutable `(latitude, longitude)` tuples, and commits updates into [`CIS4044-N-SDI-OPENMETEO-PARTIAL.db`](./CIS4044-N-SDI-OPENMETEO-PARTIAL.db)[cite: 31].
* **Functional Visualization Engine ([`chart_generator.py`](./chart_generator.py)):** Generates **10 distinct climate visualizations** via a reusable DRY functional pipeline accepting structured dictionary contracts from the database layer[cite: 31].

---

## Security & Operational Risk Controls
* **SQL Injection Prevention:** Enforces parameterized SQL statements across all city- and date-filtered queries[cite: 31].
* **Resource & Concurrency Integrity:** Uses context-managed database connections to prevent file corruption and memory leaks, while documenting SQLite3 write-lock trade-offs versus client-server RDBMS engines (e.g., PostgreSQL) for high-concurrency workloads[cite: 31].
* **API & Dependency Governance:** Evaluates schema-drift safeguards and third-party dependency pinning (`requests`, `matplotlib`) to protect downstream analytical reliability[cite: 31].

---

## Tech Stack
* **Language:** Python 3[cite: 31]
* **Libraries & Tools:** `sqlite3`, `argparse`, `requests`, `Matplotlib`, Git, VS Code[cite: 31]

---

## Repository Contents
* [`main.py`](./main.py) — `argparse` CLI entry point coordinating database queries, API updates, and chart generation[cite: 31].
* [`weather_data.py`](./weather_data.py) — `WeatherDatabase` context manager class and parameterized SQLite3 query layer[cite: 31].
* [`api_updater.py`](./api_updater.py) — Open-Meteo REST API ingestion and batch database persistence module[cite: 31].
* [`chart_generator.py`](./chart_generator.py) — Functional Matplotlib visualization suite generating 10 analytical charts[cite: 31].
* [`CIS4044-N-SDI-OPENMETEO-PARTIAL.db`](./CIS4044-N-SDI-OPENMETEO-PARTIAL.db) — SQLite3 relational weather database (1.7 MB).
* [`technical-evaluation-report.pdf`](./technical-evaluation-report.docx) — Critical software engineering evaluation covering OOP architecture, OWASP SQL injection defense, API reliability, and scalability trade-offs[cite: 31].
* [`project-notes.md`](./project-notes.md) — CLI usage instructions and module setup documentation.
