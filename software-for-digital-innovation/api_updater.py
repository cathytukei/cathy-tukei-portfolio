# Author: Cathy Tukei
# Student ID: F5416639


# api_updater.py
import datetime as dt
import json
import sqlite3
import requests
import sys
from typing import Dict, List, Optional, Tuple


# ----------------------------
# Configuration & Registry
# ----------------------------

OPEN_METEO_ARCHIVE_URL = "https://archive-api.open-meteo.com/v1/archive"

# Country and city registry with coordinates and timezones.
REGISTRY = {
    "Great Britain": {
        "timezone": "Europe/London",
        "cities": [
            {"name": "Middlesbrough", "lat": 54.5742, "lon": -1.2340, "latlong": "54.5742,-1.2340"},
            {"name": "London", "lat": 51.5074, "lon": -0.1278, "latlong": "51.5074,-0.1278"},
            {"name": "Manchester", "lat": 53.4808, "lon": -2.2426, "latlong": "53.4808,-2.2426"},
            {"name": "Edinburgh", "lat": 55.9533, "lon": -3.1883, "latlong": "55.9533,-3.1883"},
        ],
    },
    "France": {
        "timezone": "Europe/Paris",
        "cities": [
            {"name": "Toulouse", "lat": 43.6047, "lon": 1.4442, "latlong": "43.6047,1.4442"},
            {"name": "Paris", "lat": 48.8566, "lon": 2.3522, "latlong": "48.8566,2.3522"},
            {"name": "Lyon", "lat": 45.7640, "lon": 4.8357, "latlong": "45.7640,4.8357"},
            {"name": "Marseille", "lat": 43.2965, "lon": 5.3698, "latlong": "43.2965,5.3698"},
        ],
    },
}

DAILY_VARIABLES = [
    "temperature_2m_min",
    "temperature_2m_max",
    "temperature_2m_mean",
    "precipitation_sum",
]


# ----------------------------
# Database helpers
# ----------------------------

def connect_db(db_path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def get_or_create_country(conn: sqlite3.Connection, name: str, timezone: str) -> int:
    cur = conn.cursor()
    cur.execute("SELECT id FROM countries WHERE name = ?", (name,))
    row = cur.fetchone()
    if row:
        cur.execute("UPDATE countries SET timezone = ? WHERE id = ?", (timezone, row[0]))
        conn.commit()
        return row[0]

    cur.execute(
        "INSERT INTO countries (name, timezone) VALUES (?, ?)",
        (name, timezone),
    )
    conn.commit()
    return cur.lastrowid


def get_or_create_city(conn: sqlite3.Connection, name: str, country_id: int, latlong: str) -> int:
    cur = conn.cursor()
    cur.execute("SELECT id, latlong FROM cities WHERE name = ? AND country_id = ?", (name, country_id))
    row = cur.fetchone()
    if row:
        existing_id, existing_latlong = row
        if existing_latlong != latlong:
            cur.execute("UPDATE cities SET latlong = ? WHERE id = ?", (latlong, existing_id))
            conn.commit()
        return existing_id

    cur.execute(
        "INSERT INTO cities (name, country_id, latlong) VALUES (?, ?, ?)",
        (name, country_id, latlong),
    )
    conn.commit()
    return cur.lastrowid


def upsert_daily_weather_entry(
    conn: sqlite3.Connection,
    city_id: int,
    date_iso: str,
    min_temp: Optional[float],
    max_temp: Optional[float],
    mean_temp: Optional[float],
    precipitation: Optional[float],
) -> None:
    cur = conn.cursor()
    cur.execute(
        "SELECT id FROM daily_weather_entries WHERE city_id = ? AND date = ?",
        (city_id, date_iso),
    )
    row = cur.fetchone()
    if row:
        cur.execute(
            """
            UPDATE daily_weather_entries
               SET min_temp = ?, max_temp = ?, mean_temp = ?, precipitation = ?
             WHERE id = ?
            """,
            (min_temp, max_temp, mean_temp, precipitation, row[0]),
        )
    else:
        cur.execute(
            """
            INSERT INTO daily_weather_entries
                (date, min_temp, max_temp, mean_temp, precipitation, city_id)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (date_iso, min_temp, max_temp, mean_temp, precipitation, city_id),
        )
    conn.commit()


# ----------------------------
# API call and mapping
# ----------------------------

def build_api_params(lat: float, lon: float, start_date: str, end_date: str, timezone: str) -> Dict[str, str]:
    return {
        "latitude": str(lat),
        "longitude": str(lon),
        "start_date": start_date,
        "end_date": end_date,
        "daily": ",".join(DAILY_VARIABLES),
        "timezone": timezone,
    }


def fetch_daily_data(params: Dict[str, str]) -> Dict:
    resp = requests.get(OPEN_METEO_ARCHIVE_URL, params=params, timeout=60)
    resp.raise_for_status()
    return resp.json()


def parse_daily_payload(payload: Dict) -> Tuple[List[str], Dict[str, List[Optional[float]]]]:
    """
    Extracts date array and the relevant daily variables arrays from the API payload.
    Returns (dates, variables_map).
    """
    daily = payload.get("daily", {})
    dates = daily.get("time", []) or []

    def safe_list(key: str) -> List[Optional[float]]:
        arr = daily.get(key, [])
        return [None if v is None else float(v) for v in arr]

    variables = {
        "temperature_2m_min": safe_list("temperature_2m_min"),
        "temperature_2m_max": safe_list("temperature_2m_max"),
        "temperature_2m_mean": safe_list("temperature_2m_mean"),
        "precipitation_sum": safe_list("precipitation_sum"),
    }
    return dates, variables


# ----------------------------
# Main Ingestion Function (Invoked by main.py)
# ----------------------------

def ingest_city_range(
    conn: sqlite3.Connection,
    country_name: str,
    country_tz: str,
    city: Dict,
    start_date: str,
    end_date: str,
) -> None:
    """Handles the full ingestion process for a single city and date range."""
    country_id = get_or_create_country(conn, country_name, country_tz)
    city_id = get_or_create_city(conn, city["name"], country_id, city["latlong"])

    params = build_api_params(city["lat"], city["lon"], start_date, end_date, country_tz)
    payload = fetch_daily_data(params)
    dates, variables = parse_daily_payload(payload)

    # Sanity check lengths
    n = len(dates)
    if not n:
        print(f"  -> WARNING: API returned 0 days of data for {city['name']}", file=sys.stderr)
        return
        
    for key, arr in variables.items():
        if len(arr) != n:
            raise ValueError(f"Length mismatch for {key}: {len(arr)} vs {n}")

    for i in range(n):
        date_iso = dates[i]
        min_t = variables["temperature_2m_min"][i]
        max_t = variables["temperature_2m_max"][i]
        mean_t = variables["temperature_2m_mean"][i]
        precip = variables["precipitation_sum"][i]
        upsert_daily_weather_entry(conn, city_id, date_iso, min_t, max_t, mean_t, precip)
    
    print(f"  -> SUCCESS: Ingested {n} records for {city['name']} from {start_date} to {end_date}.")


def update_weather_data(db_path: str, start_date: str, end_date: str) -> None:
    """
    Orchestrates the API data fetching and database insertion for all cities
    in the REGISTRY for a given date range.
    """
    if start_date > end_date:
        print("Error: start date must be <= end date", file=sys.stderr)
        return

    print("\n[PHASE 3: API DATA INGESTION START]")
    print(f"Attempting to connect to DB: {db_path}")

    conn = None
    try:
        conn = connect_db(db_path)
        
        for country_name, cfg in REGISTRY.items():
            country_tz = cfg["timezone"]
            
            print(f"\nProcessing Country: {country_name} (Timezone: {country_tz})")
            
            for city in cfg["cities"]:
                ingest_city_range(
                    conn,
                    country_name,
                    country_tz,
                    city,
                    start_date,
                    end_date,
                )

        print("\n[PHASE 3: API DATA INGESTION COMPLETE]")
    except requests.HTTPError as e:
        print(f"\nAPI HTTP ERROR: Failed to fetch data. Status: {e.response.status_code}", file=sys.stderr)
    except Exception as e:
        print(f"\nDATABASE OR INGESTION ERROR: {e}", file=sys.stderr)
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    DEFAULT_START = "2020-01-01"
    DEFAULT_END = "2024-12-31"
    DEFAULT_DB_PATH = "CIS4044-N-SDI-OPENMETEO-PARTIAL.db" 
    
    update_weather_data(DEFAULT_DB_PATH, DEFAULT_START, DEFAULT_END)