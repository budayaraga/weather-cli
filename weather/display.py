from rich.table import Table
from rich.panel import Panel
from rich.text import Text

WEATHER_ICONS = {
    "Sunny": "\u2600\ufe0f", "Clear": "\U0001f319", "Partly cloudy": "\u26c5",
    "Cloudy": "\u2601\ufe0f", "Overcast": "\u2601\ufe0f", "Mist": "\U0001f32b\ufe0f",
    "Rain": "\U0001f327\ufe0f", "Light rain": "\U0001f326\ufe0f", "Heavy rain": "\U0001f327\ufe0f",
    "Thunderstorm": "\u26c8\ufe0f", "Snow": "\U0001f328\ufe0f", "Fog": "\U0001f32b\ufe0f",
}

class WeatherDisplay:
    def __init__(self, console):
        self.console = console

    def render_current(self, data):
        if "error" in data:
            self.console.print(f"[red]Error: {data['error']}[/]")
            return
        desc = data["description"]
        icon = WEATHER_ICONS.get(desc, "\U0001f324\ufe0f")

        text = Text()
        text.append(f"  {icon}  {desc}\n\n", style="bold")
        text.append(f"  Temperature: {data['temp_c']}\u00b0C ({data['temp_f']}\u00b0F)\n")
        text.append(f"  Feels like:  {data['feels_like_c']}\u00b0C\n")
        text.append(f"  Humidity:    {data['humidity']}%\n")
        text.append(f"  Wind:        {data['wind_kmph']} km/h {data['wind_dir']}\n")
        text.append(f"  UV Index:    {data['uv_index']}\n")
        text.append(f"  Visibility:  {data['visibility']} km\n")

        self.console.print(Panel(text, title=f"\U0001f4cd {data['city']}, {data['country']}", border_style="blue"))

    def render_forecast(self, data):
        if "error" in data:
            self.console.print(f"[red]Error: {data['error']}[/]")
            return
        table = Table(title=f"\U0001f4c5 Forecast: {data['city']}", show_lines=True)
        table.add_column("Date", style="bold")
        table.add_column("Weather")
        table.add_column("High")
        table.add_column("Low")
        table.add_column("UV")
        table.add_column("Sunrise")
        table.add_column("Sunset")

        for f in data["forecasts"]:
            icon = WEATHER_ICONS.get(f["description"], "")
            table.add_row(
                f["date"], f"{icon} {f['description']}",
                f"{f['max_temp_c']}\u00b0C", f"{f['min_temp_c']}\u00b0C",
                str(f["uv_index"]), f["sunrise"], f["sunset"]
            )
        self.console.print(table)

    def render_hourly(self, data):
        if "error" in data:
            self.console.print(f"[red]Error: {data['error']}[/]")
            return
        table = Table(title="\u23f0 Hourly Forecast", show_lines=True)
        table.add_column("Time", style="bold")
        table.add_column("Temp")
        table.add_column("Weather")
        table.add_column("Rain %")
        for h in data["hours"]:
            table.add_row(h["time"], f"{h['temp_c']}\u00b0C", h["description"], f"{h['chance_of_rain']}%")
        self.console.print(table)
