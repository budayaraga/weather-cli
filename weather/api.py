import httpx

class WeatherAPI:
    BASE_URL = "https://wttr.in"

    def current(self, city: str) -> dict:
        try:
            r = httpx.get(f"{self.BASE_URL}/{city}?format=j1", timeout=10)
            data = r.json()
            current = data["current_condition"][0]
            area = data["nearest_area"][0]
            return {
                "city": area["areaName"][0]["value"],
                "country": area["country"][0]["value"],
                "temp_c": current["temp_C"],
                "temp_f": current["temp_F"],
                "feels_like_c": current["FeelsLikeC"],
                "feels_like_f": current["FeelsLikeF"],
                "humidity": current["humidity"],
                "wind_kmph": current["windspeedKmph"],
                "wind_dir": current["winddir16Point"],
                "description": current["weatherDesc"][0]["value"],
                "visibility": current["visibility"],
                "uv_index": current["uvIndex"],
                "pressure": current["pressure"],
                "cloud_cover": current["cloudcover"],
            }
        except Exception as e:
            return {"error": str(e)}

    def forecast(self, city: str, days: int = 5) -> dict:
        try:
            r = httpx.get(f"{self.BASE_URL}/{city}?format=j1", timeout=10)
            data = r.json()
            area = data["nearest_area"][0]
            forecasts = []
            for day in data["weather"][:days]:
                forecasts.append({
                    "date": day["date"],
                    "max_temp_c": day["maxtempC"],
                    "min_temp_c": day["mintempC"],
                    "max_temp_f": day["maxtempF"],
                    "min_temp_f": day["mintempF"],
                    "description": day["hourly"][4]["weatherDesc"][0]["value"],
                    "uv_index": day["uvIndex"],
                    "sunrise": day["astronomy"][0]["sunrise"],
                    "sunset": day["astronomy"][0]["sunset"],
                })
            return {"city": area["areaName"][0]["value"], "forecasts": forecasts}
        except Exception as e:
            return {"error": str(e)}

    def hourly(self, city: str) -> dict:
        try:
            r = httpx.get(f"{self.BASE_URL}/{city}?format=j1", timeout=10)
            data = r.json()
            hours = []
            for h in data["weather"][0]["hourly"]:
                hours.append({
                    "time": f"{int(h['time'])//100:02d}:00",
                    "temp_c": h["tempC"],
                    "temp_f": h["tempF"],
                    "description": h["weatherDesc"][0]["value"],
                    "chance_of_rain": h["chanceofrain"],
                })
            return {"hours": hours}
        except Exception as e:
            return {"error": str(e)}
