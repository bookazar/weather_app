
import os, sys, requests

API = "https://api.openweathermap.org/data/2.5/weather"

def weather(city):
    key = os.getenv("OPENWEATHER_API_KEY")
    if not key:
        raise SystemExit("Set OPENWEATHER_API_KEY")
    r = requests.get(API, params={"q": city, "appid": key, "units": "metric"}, timeout=10)
    r.raise_for_status()
    d = r.json()
    print(f"{d['name']}: {d['weather'][0]['description']}, {d['main']['temp']}°C")

if __name__ == "__main__":
    city = sys.argv[1] if len(sys.argv) > 1 else "Bangkok"
    weather(city)
