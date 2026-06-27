import requests

# Get free key at https://openweathermap.org/api
API_KEY = "YOUR_API_KEY_HERE"

SEASON_MAP = {
    range(3,6):  "Summer (Zaid)",
    range(6,10): "Monsoon (Kharif)",
    range(10,12):"Post-Monsoon (Rabi)",
    range(0,3):  "Winter (Rabi)"
}

def get_season_by_month(month):
    for rng, name in SEASON_MAP.items():
        if month in rng:
            return name
    return "Winter (Rabi)"

def get_weather(city="Tiruchirappalli"):
    """Fetch real weather. Falls back to demo data if API key not set."""
    if API_KEY == "YOUR_API_KEY_HERE":
        from datetime import datetime
        return {
            "city": city,
            "temp": 34,
            "humidity": 72,
            "rainfall": 8,
            "description": "Partly Cloudy",
            "season": get_season_by_month(datetime.now().month),
            "demo": True
        }
    try:
        url = "http://api.openweathermap.org/data/2.5/weather"
        params = {"q": city, "appid": API_KEY, "units": "metric"}
        res = requests.get(url, params=params, timeout=5).json()
        from datetime import datetime
        
        forecast_url = "http://api.openweathermap.org/data/2.5/forecast"
        f_res = requests.get(forecast_url, params=params, timeout=5).json()
        forecast = []
        if "list" in f_res:
            for item in f_res["list"][::8][:5]:
                forecast.append({
                    "date": datetime.fromtimestamp(item["dt"]).strftime('%A, %b %d'),
                    "temp": round(item["main"]["temp"], 1),
                    "rainfall": round(item.get("rain", {}).get("3h", 0), 1),
                    "description": item["weather"][0]["description"].title(),
                    "wind": round(item["wind"]["speed"], 1)
                })
        
        return {
            "city": city,
            "temp": round(res["main"]["temp"], 1),
            "humidity": res["main"]["humidity"],
            "rainfall": round(res.get("rain", {}).get("1h", 0), 1),
            "description": res["weather"][0]["description"].title(),
            "season": get_season_by_month(datetime.now().month),
            "demo": False,
            "forecast": forecast
        }
    except Exception:
        from datetime import datetime
        return {
            "city": city, "temp": 30, "humidity": 65,
            "rainfall": 0, "description": "Clear Sky",
            "season": get_season_by_month(datetime.now().month),
            "demo": True,
            "forecast": [
                {"date": "Tomorrow", "temp": 32, "rainfall": 0, "description": "Sunny", "wind": 5.2},
                {"date": "Day 2", "temp": 33, "rainfall": 12, "description": "Light Rain", "wind": 4.1},
                {"date": "Day 3", "temp": 31, "rainfall": 45, "description": "Heavy Rain", "wind": 8.0},
                {"date": "Day 4", "temp": 28, "rainfall": 2, "description": "Cloudy", "wind": 6.3},
                {"date": "Day 5", "temp": 29, "rainfall": 0, "description": "Clear", "wind": 5.5}
            ]
        }
