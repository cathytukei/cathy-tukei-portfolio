# Author: Cathy Tukei
# Student ID: F5416639

# weather_data.py
import sqlite3

class WeatherDatabase:
    """
    Encapsulates all database connection and query logic for the weather application.
    Implements a context manager for reliable connection handling.
    """

    def __init__(self, db_path):
        self.db_path = db_path
        self.conn = None

    def __enter__(self):
        """Open the database connection."""
        try:
            self.conn = sqlite3.connect(self.db_path)
            self.conn.row_factory = sqlite3.Row  # Enable dict-like access to rows
            return self
        except sqlite3.Error as e:
            print(f"Database connection error: {e}")
            raise

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Close the database connection."""
        if self.conn:
            self.conn.close()

    def _execute_query(self, query: str, params=()):
        """A private helper method to execute a query and fetch all results."""
        if not self.conn:
            raise sqlite3.Error("Database connection is not open.")
        
        try:
            cursor = self.conn.cursor()
            cursor.execute(query, params)
            # Convert rows to standard dictionaries before returning
            return [dict(row) for row in cursor.fetchall()]
        except sqlite3.OperationalError as ex:
            print(f"Database Query Error: {ex}")
            return []

    # ===============================================
    # PHASE 1: QUERY & PROCESSING METHODS (11 methods)
    # ===============================================

    def select_all_countries(self):
        """Retrieves ID, name, and timezone for all countries."""
        query = "SELECT id, name, timezone FROM countries"
        return self._execute_query(query)

    def select_all_cities(self):
        """Retrieves ID, name, country_id, and latlong for all cities."""
        query = "SELECT id, name, country_id, latlong FROM cities"
        return self._execute_query(query)

    def average_annual_temperature(self, city_id, year):
        """Calculates the average mean temperature for a specific city in a given year."""
        if not isinstance(city_id, int) or not isinstance(year, int) or year < 1900:
            raise ValueError("City ID must be an integer and Year must be a valid four-digit integer.")
        
        query = """
            SELECT AVG(mean_temp) AS avg_temp
            FROM daily_weather_entries
            WHERE city_id = ? AND strftime('%Y', date) = ?
        """
        results = self._execute_query(query, (city_id, str(year)))
        
        if results and results[0]['avg_temp'] is not None:
            return results[0]['avg_temp']
        return None

    def average_seven_day_precipitation(self, city_id, start_date):
        """Calculates the average precipitation over a 7-day period starting from a given date."""
        if not isinstance(city_id, int):
            raise ValueError("City ID must be an integer.")
        if not (isinstance(start_date, str) and len(start_date) == 10 and start_date[4] == '-' and start_date[7] == '-'):
            raise ValueError("Start date must be in 'YYYY-MM-DD' format.")

        query = """
            SELECT AVG(precipitation) AS avg_precip
            FROM daily_weather_entries
            WHERE city_id = ? AND date BETWEEN ? AND date(?, '+6 days')
        """
        results = self._execute_query(query, (city_id, start_date, start_date))
        
        if results and results[0]['avg_precip'] is not None:
            return results[0]['avg_precip']
        return None

    def average_mean_temp_by_city(self, date_from, date_to):
        """Calculates the average mean temperature for all cities between two dates."""
        query = """
            SELECT cities.name, AVG(daily_weather_entries.mean_temp) AS avg_temp
            FROM daily_weather_entries
            JOIN cities ON daily_weather_entries.city_id = cities.id
            WHERE date BETWEEN ? AND ?
            GROUP BY cities.name
        """
        return self._execute_query(query, (date_from, date_to))

    def average_annual_precipitation_by_country(self, year):
        """Calculates the average annual precipitation for all countries in a given year."""
        if not isinstance(year, int) or year < 1900:
            raise ValueError("Year must be a valid four-digit integer.")
            
        query = """
            SELECT countries.name, AVG(daily_weather_entries.precipitation) AS avg_precip
            FROM daily_weather_entries
            JOIN cities ON daily_weather_entries.city_id = cities.id
            JOIN countries ON cities.country_id = countries.id
            WHERE strftime('%Y', date) = ?
            GROUP BY countries.name
        """
        return self._execute_query(query, (str(year),))

    def hottest_day_per_city(self):
        """Finds the date and max temperature for the hottest day recorded in each city."""
        query = """
            SELECT cities.name, date, MAX(max_temp) AS hottest
            FROM daily_weather_entries
            JOIN cities ON daily_weather_entries.city_id = cities.id
            GROUP BY cities.name
        """
        return self._execute_query(query)

    def coldest_day_per_country(self):
        """Finds the date and min temperature for the coldest day recorded in each country."""
        query = """
            SELECT countries.name, date, MIN(min_temp) AS coldest
            FROM daily_weather_entries
            JOIN cities ON daily_weather_entries.city_id = cities.id
            JOIN countries ON cities.country_id = countries.id
            GROUP BY countries.name
        """
        return self._execute_query(query)

    def wettest_city(self):
        """Finds the city with the highest total recorded precipitation."""
        query = """
            SELECT cities.name, SUM(daily_weather_entries.precipitation) AS total_precip
            FROM daily_weather_entries
            JOIN cities ON daily_weather_entries.city_id = cities.id
            GROUP BY cities.name
            ORDER BY total_precip DESC
            LIMIT 1
        """
        results = self._execute_query(query)
        return results[0] if results else None

    def temperature_range_by_city(self, year):
        """Calculates the difference between the maximum high and minimum low temperature for each city in a year."""
        if not isinstance(year, int) or year < 1900:
            raise ValueError("Year must be a valid four-digit integer.")

        query = """
            SELECT cities.name,
                   MAX(max_temp) - MIN(min_temp) AS temp_range
            FROM daily_weather_entries
            JOIN cities ON daily_weather_entries.city_id = cities.id
            WHERE strftime('%Y', date) = ?
            GROUP BY cities.name
        """
        return self._execute_query(query, (str(year),))

    def monthly_avg_weather_by_city(self, city_id, year):
        """Calculates the average mean temperature and precipitation for each month of a given city and year."""
        if not isinstance(city_id, int) or not isinstance(year, int) or year < 1900:
            raise ValueError("City ID must be an integer and Year must be a valid four-digit integer.")

        query = """
            SELECT strftime('%m', date) AS month,
                   AVG(mean_temp) AS avg_temp,
                   AVG(precipitation) AS avg_precip
            FROM daily_weather_entries
            WHERE city_id = ? AND strftime('%Y', date) = ?
            GROUP BY month
            ORDER BY month
        """
        return self._execute_query(query, (city_id, str(year)))

    def compare_countries_weather(self):
        """Calculates overall average mean temperature and precipitation for all countries."""
        query = """
            SELECT countries.name,
                   AVG(daily_weather_entries.mean_temp) AS avg_temp,
                   AVG(daily_weather_entries.precipitation) AS avg_precip
            FROM daily_weather_entries
            JOIN cities ON daily_weather_entries.city_id = cities.id
            JOIN countries ON cities.country_id = countries.id
            GROUP BY countries.name
        """
        return self._execute_query(query)

    # ===============================================
    # PHASE 2: CHART DATA FETCHERS (10 methods)
    # ===============================================

    def fetch_middlesbrough_jan_precip(self):
        """Chart 1: Middlesbrough precipitation for a week in January 2020."""
        query = """
            SELECT date, precipitation FROM daily_weather_entries
            JOIN cities ON cities.id = daily_weather_entries.city_id
            WHERE cities.name = 'Middlesbrough'
            AND date BETWEEN '2020-01-01' AND '2020-01-07'
            ORDER BY date;
        """
        return self._execute_query(query)

    def fetch_london_paris_precip(self):
        """Chart 2: Total precipitation for London vs Paris for a week in Feb 2020."""
        query = """
            SELECT cities.name, SUM(precipitation) AS total_precip FROM daily_weather_entries
            JOIN cities ON cities.id = daily_weather_entries.city_id
            WHERE date BETWEEN '2020-02-01' AND '2020-02-07'
            AND cities.name IN ('London', 'Paris')
            GROUP BY cities.name;
        """
        return self._execute_query(query)

    def fetch_yearly_precip_by_country(self):
        """Chart 3: Average yearly precipitation by country."""
        query = """
            SELECT countries.name, strftime('%Y', date) AS year, AVG(precipitation) AS avg_precip
            FROM daily_weather_entries
            JOIN cities ON cities.id = daily_weather_entries.city_id
            JOIN countries ON countries.id = cities.country_id
            GROUP BY countries.name, strftime('%Y', date)
            ORDER BY countries.name, strftime('%Y', date);
        """
        return self._execute_query(query)

    def fetch_london_temp_range(self):
        """Chart 4: Grouped Min/Max/Mean temps for London (Jan 2021 week)."""
        query = """
            SELECT date, min_temp, max_temp, mean_temp
            FROM daily_weather_entries
            JOIN cities ON cities.id = daily_weather_entries.city_id
            WHERE cities.name = 'London'
            AND date BETWEEN '2021-01-04' AND '2021-01-10'
            ORDER BY date;
        """
        return self._execute_query(query)

    def fetch_paris_min_max_temps(self):
        """Chart 5: Min & Max temps for Paris (March 2022)."""
        query = """
            SELECT date, min_temp, max_temp
            FROM daily_weather_entries
            JOIN cities ON cities.id = daily_weather_entries.city_id
            WHERE cities.name = 'Paris'
            AND date BETWEEN '2022-03-01' AND '2022-03-31'
            ORDER BY date;
        """
        return self._execute_query(query)

    def fetch_avg_temp_vs_rainfall_2023(self):
        """Chart 6: Scatter: Avg temp vs Avg rainfall (Cities, 2023)."""
        query = """
            SELECT cities.name, AVG(mean_temp) AS avg_temp, AVG(precipitation) AS avg_precip
            FROM daily_weather_entries
            JOIN cities ON cities.id = daily_weather_entries.city_id
            WHERE strftime('%Y', date) = '2023'
            GROUP BY cities.name
            ORDER BY cities.name;
        """
        return self._execute_query(query)

    def fetch_toulouse_monthly_temp_trend(self):
        """Chart 7: Monthly mean temp trend for Toulouse (2020–2024)."""
        query = """
            SELECT strftime('%Y-%m', date) AS month, AVG(mean_temp) AS avg_temp
            FROM daily_weather_entries
            JOIN cities ON cities.id = daily_weather_entries.city_id
            WHERE cities.name = 'Toulouse'
            GROUP BY strftime('%Y-%m', date)
            ORDER BY strftime('%Y-%m', date);
        """
        return self._execute_query(query)

    def fetch_total_precip_by_city_2021(self):
        """Chart 8: Horizontal bar: Total precipitation by city (2021)."""
        query = """
            SELECT cities.name, SUM(precipitation) AS total_precip
            FROM daily_weather_entries
            JOIN cities ON cities.id = daily_weather_entries.city_id
            WHERE strftime('%Y', date) = '2021'
            GROUP BY cities.name
            ORDER BY cities.name;
        """
        return self._execute_query(query)

    def fetch_middlesbrough_july_temps(self):
        """Chart 9: Stacked bar: Min/Max temps for Middlesbrough in July 2022."""
        query = """
            SELECT date, min_temp, max_temp
            FROM daily_weather_entries
            JOIN cities ON cities.id = daily_weather_entries.city_id
            WHERE cities.name = 'Middlesbrough'
            AND date BETWEEN '2022-07-01' AND '2022-07-07'
            ORDER BY date;
        """
        return self._execute_query(query)

    def fetch_precip_share_by_country(self):
        """Chart 10: Pie chart: Share of precipitation by country (Total)."""
        query = """
            SELECT countries.name, SUM(precipitation) AS total_precip
            FROM daily_weather_entries
            JOIN cities ON cities.id = daily_weather_entries.city_id
            JOIN countries ON cities.country_id = countries.id
            GROUP BY countries.name
            ORDER BY countries.name;
        """
        return self._execute_query(query)