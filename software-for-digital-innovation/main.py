
# Author: Cathy Tukei
# Student ID: F5416639


# main.py (FINAL VERSION for Phases 1, 2, and 3)
import argparse
import datetime as dt
import sys

# Import core modules
from weather_data import WeatherDatabase
from chart_generator import plot_all_charts, get_chart_descriptions
# Import Phase 3 module
from api_updater import update_weather_data, ingest_city_range


DB_PATH = "CIS4044-N-SDI-OPENMETEO-PARTIAL.db"
# Helper function to print results cleanly
def print_results(title: str, results):
    print(f"\n--- {title} ---")
    if not results:
        print("No data found.")
        return

    if not isinstance(results, list):
        results = [results]

    keys = list(results[0].keys())
    header = " | ".join(k.capitalize().replace('_', ' ') for k in keys)
    print(header)
    print("-" * len(header))

    for row in results:
        output_parts = []
        for key, value in row.items():
            # ADJUSTED PART: Ensures all floats/ints that aren't IDs show 2 decimal places
            if isinstance(value, (float, int)) and not key.endswith('_id') and key != 'id':
                output_parts.append(f"{value:.2f}")
            else:
                output_parts.append(str(value))
        print(" | ".join(output_parts))
    print("-" * len(header))


def run_reports(db: WeatherDatabase):
    """Executes all Phase 1 queries and Phase 2 charts."""
    print("================== PHASE 1: QUERY RESULTS ==================")
    
    # Satisfactory
    countries = db.select_all_countries()
    print_results("All Countries", countries)
    cities = db.select_all_cities()
    print_results("All Cities", cities)

    # Good 
    # ... (All Phase 1 query execution as defined previously) ...
    try:
        avg_temp = db.average_annual_temperature(city_id=1, year=2021)
        print(f"\n--- Average Annual Temperature (City 1, 2021) ---")
        if avg_temp is not None:
            # ADJUSTED PART: Force 2 decimal places here as well
            print(f"Result: {avg_temp:.2f}°C")
        else:
            print("Result: No data.")
    except ValueError as e:
        print(f"Input Error: {e}")

    # Very Good
    avg_temp_by_city = db.average_mean_temp_by_city(date_from="2020-01-01", date_to="2020-12-31")
    print_results("Average Mean Temperature by City (2020)", avg_temp_by_city)

    # Excellent
    hottest_days = db.hottest_day_per_city()
    print_results("Hottest Day Per City", hottest_days)
    # ... (All remaining Phase 1 calls) ...
    country_comparison = db.compare_countries_weather()
    print_results("Overall Country Weather Comparison", country_comparison)


    ## ================== PHASE 2: CHART GENERATION ==================
    print("\n================== PHASE 2: CHART GENERATION ==================")
    
    # Collect data for all 10 charts
    chart_data = [
        db.fetch_middlesbrough_jan_precip(),
        db.fetch_london_paris_precip(),
        db.fetch_yearly_precip_by_country(),
        db.fetch_london_temp_range(),
        db.fetch_paris_min_max_temps(),
        db.fetch_avg_temp_vs_rainfall_2023(),
        db.fetch_toulouse_monthly_temp_trend(),
        db.fetch_total_precip_by_city_2021(),
        db.fetch_middlesbrough_july_temps(),
        db.fetch_precip_share_by_country(),
    ]
    
    # Plot the charts
    plot_all_charts(chart_data)
    print("Successfully generated 10 Matplotlib charts.")


def valid_date(s: str) -> str:
    """Helper function for argparse date validation."""
    try:
        dt.date.fromisoformat(s)
        return s
    except ValueError:
        raise argparse.ArgumentTypeError(f"Invalid date: {s}. Use YYYY-MM-DD")


def setup_cli() -> argparse.ArgumentParser:
    """Creates a CLI structure to handle reports or update functions."""
    parser = argparse.ArgumentParser(
        description="Weather Data Analysis and Ingestion Tool."
    )
    
    # ====================================================
    # Subparsers for different commands (run OR update)
    # ====================================================
    subparsers = parser.add_subparsers(dest="command")

    # 1. 'run' command: Executes Phase 1 and 2
    run_parser = subparsers.add_parser(
        "run", 
        help="Run all Phase 1 queries and Phase 2 charts."
    )
    
    # 2. 'update' command: Executes Phase 3 API ingestion
    update_parser = subparsers.add_parser(
        "update", 
        help="Update the database with fresh data from the Open-Meteo API (Phase 3)."
    )
    update_parser.add_argument(
        "--start",
        type=valid_date,
        default="2020-01-01",
        help="Start date for ingestion (ISO, default 2020-01-01).",
    )
    update_parser.add_argument(
        "--end",
        type=valid_date,
        default="2024-12-31",
        help="End date for ingestion (ISO, default 2024-12-31).",
    )
    
    return parser


# Main runner
if __name__ == "__main__":
    parser = setup_cli()
    args = parser.parse_args()

    # DEFAULT TO 'run' IF NO COMMAND PROVIDED
    if not args.command:
        args.command = "run"

    if args.command == "run":
        try:
            with WeatherDatabase(DB_PATH) as db:
                print("Database connection successful.")
                run_reports(db)
        except Exception as e:
            print(f"\nFATAL APPLICATION ERROR: {e}", file=sys.stderr)
            sys.exit(1)
            
    elif args.command == "update":
        # Invokes the function from the api_updater module
        update_weather_data(DB_PATH, args.start, args.end)
        sys.exit(0)