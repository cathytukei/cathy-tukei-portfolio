# Weather Data Analysis and Ingestion Tool

This application is designed to manage, analyze and visualize weather data from an SQLite3 database. It integrates database querying (Phase 1), data visualization using Matplotlib (Phase 2) and external data acquisition via the Open-Meteo API (Phase 3).

## Getting Started

The application is run entirely via the Command Line Interface (CLI) using `main.py`.

### Prerequisites

You need Python installed, along with the following libraries:

```bash
pip install requests matplotlib
````

### Execution Commands

| Task | Command | Description |
| :--- | :--- | :--- |
| **Run All Reports** | `python main.py run` | Executes all Phase 1 database queries and generates all 10 Phase 2 charts. |
| **Update Database** | `python main.py update` | Fetches fresh data from the Open-Meteo API for all registered cities (defaults to 2020-01-01 to 2024-12-31). |
| **Update Custom Range** | `python main.py update --start YYYY-MM-DD --end YYYY-MM-DD` | Fetches data only for the specified date range. |

-----

## Phase 1: Database Querying and Analysis

This phase demonstrates competency in interacting with the `CIS4044-N-SDI-OPENMETEO-PARTIAL.db` database using the `weather_data.py` module. All SQL execution is encapsulated within the `WeatherDatabase` class methods.

**Query Competency:** All 11 required queries covering Satisfactory, Good, Very Good and Excellent criteria are implemented.

**Key Database Features:**

  * **Context Manager:** The `WeatherDatabase` class uses Python's context manager (`__enter__` and `__exit__`) to ensure reliable connection opening and closing.
  * **Data Access Layer:** Methods like `select_all_countries()` and `average_annual_temperature()` abstract the raw SQL, maintaining modularity.

-----

## Phase 2: Data Visualization (Charts)

This phase utilizes the data fetched from the database in Phase 1 to generate 10 distinct weather charts using the **Matplotlib** library. The plotting logic is isolated within the `chart_generator.py` module.

### Generated Charts and Insights

#### 1\. January Precipitation (Middlesbrough)

  * **Chart Type:** Vertical Bar Chart
  * **Data Focus:** Daily rainfall (mm) for the first week of Jan 2020.
  * **Insight:** Visualizes **daily variation** in rainfall over a short winter period in a single city.

#### 2\. Total Precipitation Comparison (London vs Paris)

  * **Chart Type:** Vertical Bar Chart (Comparison)
  * **Data Focus:** Total rainfall (mm) between London and Paris for the first week of Feb 2020.
  * **Insight:** Allows a **direct comparison** of total rainfall between two key European capitals over an identical period.

#### 3\. Average Yearly Precipitation by Country

  * **Chart Type:** Vertical Bar Chart (Multi-Grouped)
  * **Data Focus:** Average daily precipitation grouped by both country and year.
  * **Insight:** Shows **longitudinal trends** and compares the average wetness of the countries year-over-year.

#### 4\. London Temp Range (Min/Max/Mean)

  * **Chart Type:** Grouped Bar Chart
  * **Data Focus:** Daily minimum, maximum, and mean temperatures (°C) for a single week in London (Jan 2021).
  * **Insight:** Compares the three main temperature metrics side-by-side, clearly illustrating the **diurnal temperature range**.

#### 5\. Paris Min/Max Temps Trend

  * **Chart Type:** Line Chart
  * **Data Focus:** Daily minimum and maximum temperatures (°C) throughout March 2022.
  * **Insight:** Visualizes the **temporal trend** of temperature over a month, showing how the min and max temperatures track together.

#### 6\. Avg Temp vs Rainfall Scatter

  * **Chart Type:** Scatter Plot
  * **Data Focus:** Average temperature (°C) versus average precipitation (mm) for all cities in 2023.
  * **Insight:** Explores the **correlation** between temperature and rainfall across different locations.

#### 7\. Toulouse Monthly Mean Temp Trend

  * **Chart Type:** Line Chart (Longitudinal Trend)
  * **Data Focus:** Average mean temperature grouped by month and year for Toulouse (2020–2024).
  * **Insight:** Displays the **long-term seasonal temperature pattern**, revealing any multi-year trends.

#### 8\. Total Precipitation by City (2021)

  * **Chart Type:** Horizontal Bar Chart
  * **Data Focus:** Total cumulative annual rainfall (mm) recorded by each city in 2021.
  * **Insight:** Compares the **overall wetness** of all tracked cities for a single year.

#### 9\. Stacked Temps (Middlesbrough)

  * **Chart Type:** Stacked Bar Chart
  * **Data Focus:** Daily minimum and maximum temperatures (°C) for one week in Middlesbrough (July 2022).
  * **Insight:** Demonstrates the use of a stacked chart to visualize the daily temperature range.

#### 10\. Precipitation Share by Country

  * **Chart Type:** Pie Chart
  * **Data Focus:** Total cumulative precipitation summed by country.
  * **Insight:** Shows the **proportional contribution** (percentage share) of each country to the total precipitation recorded.

-----

## Phase 3: API Data Ingestion

This phase implements the retrieval of new historical weather data from the **Open-Meteo Archive API** and integrates it into the database.

### Key Enhancements

  * **Command Line Interface (CLI):** The `main.py` entry point uses the `argparse` module to provide a dedicated `update` command, allowing users to specify date ranges directly.
  * **Robust UPSERT Logic:** The `upsert_daily_weather_entry` function checks for the existence of a daily record (using `city_id` and `date`). It performs an **UPDATE** if the record exists or an **INSERT** if it is new, preventing data duplication and allowing safe re-runs.
  * **Modular Architecture:** The API logic is entirely contained within `api_updater.py`, maintaining separation from the database query and plotting modules.
  * **Expanded Registry:** The internal registry includes additional cities (e.g., Manchester, Edinburgh, Lyon, Marseille) beyond the core four, fulfilling the requirement to add more cities and demonstrating **geocoding** capabilities (fixed coordinates).

### API Variables Ingested

  * `temperature_2m_min` (`min_temp`)
  * `temperature_2m_max` (`max_temp`)
  * `temperature_2m_mean` (`mean_temp`)
  * `precipitation_sum` (`precipitation`)

<!-- end list -->