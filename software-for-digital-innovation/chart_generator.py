# Author: Cathy Tukei
# Student ID: F5416639


# chart_generator.py
import matplotlib.pyplot as plt
# Note: matplotlib is the only functional library used here.

def plot_all_charts(data_list):
    """
    Generates all 10 Matplotlib charts based on the provided pre-fetched data.
    """
    fig, axes = plt.subplots(5, 2, figsize=(20, 25))
    axes = axes.flatten()
    
    chart_titles = [
        "1. Jan Precipitation (Middlesbrough, 2020-01-01 to 2020-01-07)",
        "2. Total Precipitation (London vs Paris, 2020-02-01 to 2020-02-07)",
        "3. Average Yearly Precipitation by Country and Year",
        "4. London Temps (Min/Max/Mean) 2021-01-04 to 2021-01-10",
        "5. Paris Min/Max Temps (March 2022)",
        "6. Scatter: Avg Temp vs Avg Rainfall (Cities, 2023)",
        "7. Mean Temp Trend (Toulouse 2020–2024)",
        "8. Horizontal bar: Total Precipitation by City (2021)",
        "9. Stacked Temps for a week in July (Middlesbrough, 2022-07-01 to 2022-07-07)",
        "10. Pie Chart: Precipitation Share by Country (Total)",
    ]

    for i, data in enumerate(data_list):
        ax = axes[i]
        title = chart_titles[i]
        ax.set_title(title)
        
        if not data:
            ax.text(0.5, 0.5, "No data found for this chart.", ha="center")
            continue

        if i == 0: # 1. Middlesbrough precipitation (Bar)
            dates = [row['date'] for row in data]
            prec = [row['precipitation'] for row in data]
            ax.bar(dates, prec, color="tab:orange")
            ax.set_ylabel("mm")
            ax.tick_params(axis="x", rotation=45)
            
        elif i == 1: # 2. London vs Paris precipitation (Bar)
            cities = [row['name'] for row in data]
            prec = [row['total_precip'] for row in data]
            palette = plt.cm.Set2(range(len(cities)))
            ax.bar(cities, prec, color=palette)
            ax.set_ylabel("mm")
            
        elif i == 2: # 3. Average yearly precipitation by country (Bar)
            countries = [row['name'] for row in data]
            years = [row['year'] for row in data]
            avg_prec = [row['avg_precip'] for row in data]
            labels = [f"{c}-{y}" for c, y in zip(countries, years)]
            palette = plt.cm.tab20(range(len(countries)))
            ax.bar(labels, avg_prec, color=palette)
            ax.set_ylabel("mm (avg)")
            ax.tick_params(axis="x", rotation=90)
            
        elif i == 3: # 4. Grouped Min/Max/Mean temps for London (Grouped Bar)
            dates = [row['date'] for row in data]
            min_t = [row['min_temp'] for row in data]
            max_t = [row['max_temp'] for row in data]
            mean_t = [row['mean_temp'] for row in data]
            x = range(len(dates))
            ax.bar(x, min_t, width=0.25, label="Min", color="skyblue")
            ax.bar([i + 0.25 for i in x], max_t, width=0.25, label="Max", color="salmon")
            ax.bar([i + 0.5 for i in x], mean_t, width=0.25, label="Mean", color="lightgreen")
            ax.set_xticks([i + 0.25 for i in x])
            ax.set_xticklabels(dates, rotation=45)
            ax.legend()
            ax.set_ylabel("°C")
            
        elif i == 4: # 5. Min & Max temps for Paris (Line)
            dates = [row['date'] for row in data]
            min_t = [row['min_temp'] for row in data]
            max_t = [row['max_temp'] for row in data]
            ax.plot(dates, min_t, label="Min Temp", color="blue")
            ax.plot(dates, max_t, label="Max Temp", color="red")
            ax.legend()
            ax.tick_params(axis="x", rotation=90)
            ax.set_ylabel("°C")
            
        elif i == 5: # 6. Avg temp vs Avg rainfall (Scatter)
            cities = [row['name'] for row in data]
            avg_t = [row['avg_temp'] for row in data]
            avg_r = [row['avg_precip'] for row in data]
            palette = plt.cm.Paired(range(len(cities)))
            ax.scatter(avg_t, avg_r, c=palette)
            for j, city in enumerate(cities):
                ax.text(avg_t[j], avg_r[j], city)
            ax.set_xlabel("Avg Temp (°C)")
            ax.set_ylabel("Avg Rainfall (mm)")
            ax.grid(True, linestyle="--", alpha=0.3)
            
        elif i == 6: # 7. Monthly mean temp trend for Toulouse (Line)
            months = [row['month'] for row in data]
            avg_t = [row['avg_temp'] for row in data]
            ax.plot(months, avg_t, color="tab:purple")
            ax.tick_params(axis="x", rotation=90)
            ax.set_ylabel("°C (avg)")
            
        elif i == 7: # 8. Horizontal bar: Total precipitation by city (Barh)
            cities = [row['name'] for row in data]
            total_prec = [row['total_precip'] for row in data]
            palette = plt.cm.Set3(range(len(cities)))
            ax.barh(cities, total_prec, color=palette)
            ax.set_xlabel("mm (total)")
            
        elif i == 8: # 9. Stacked bar: Min/Max temps for Middlesbrough (Stacked Bar)
            dates = [row['date'] for row in data]
            min_t = [row['min_temp'] for row in data]
            max_t = [row['max_temp'] for row in data]
            ax.bar(dates, min_t, label="Min", color="skyblue")
            ax.bar(dates, max_t, bottom=min_t, label="Max", color="salmon")
            ax.legend()
            ax.tick_params(axis="x", rotation=45)
            ax.set_ylabel("°C")
            
        elif i == 9: # 10. Pie chart: Share of precipitation by country (Pie)
            countries = [row['name'] for row in data]
            total_prec = [row['total_precip'] for row in data]
            palette = plt.cm.tab20(range(len(countries)))
            ax.pie(total_prec, labels=countries, autopct="%1.1f%%", colors=palette)
            ax.axis('equal') 
            
    plt.tight_layout()
    plt.show()

# Helper function to generate chart descriptions for the README
def get_chart_descriptions():
    descriptions = [
        "**1. January Precipitation (Middlesbrough):** A bar chart showing daily rainfall (mm) for the first week of Jan 2020.",
        "**2. Total Precipitation Comparison (London vs Paris):** A bar chart comparing the total rainfall (mm) between the two cities for the first week of Feb 2020.",
        "**3. Average Yearly Precipitation by Country:** A bar chart illustrating the average daily precipitation (mm) grouped by country and year.",
        "**4. London Temp Range (Min/Max/Mean):** A grouped bar chart showing the minimum, maximum, and mean daily temperatures (°C) for a week in Jan 2021.",
        "**5. Paris Min/Max Temps Trend:** A line chart showing the trend of minimum and maximum daily temperatures (°C) throughout March 2022.",
        "**6. Avg Temp vs Rainfall Scatter:** A scatter plot comparing the average temperature (°C) against the average rainfall (mm) for all cities in 2023.",
        "**7. Toulouse Monthly Mean Temp Trend:** A line chart showing the long-term monthly average temperature trend (°C) for Toulouse.",
        "**8. Total Precipitation by City (2021):** A horizontal bar chart comparing the total annual rainfall (mm) recorded by each city in 2021.",
        "**9. Stacked Temps (Middlesbrough):** A stacked bar chart illustrating the minimum and maximum temperatures (°C) for a week in July 2022.",
        "**10. Precipitation Share by Country:** A pie chart showing the percentage share of the total recorded precipitation distributed among the countries."
    ]
    return "\n".join(descriptions)