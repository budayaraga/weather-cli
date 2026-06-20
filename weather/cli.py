import click
from weather.api import WeatherAPI
from weather.display import WeatherDisplay
from weather.config import Config
from rich.console import Console

console = Console()
api = WeatherAPI()
display = WeatherDisplay(console)
config = Config()

@click.group()
def cli():
    """Weather CLI - Beautiful terminal weather"""
    pass

@cli.command()
@click.argument("city", required=False)
def current(city):
    """Show current weather"""
    city = city or config.get_default()
    if not city:
        console.print("[red]No city specified. Use: weather current <city>[/]")
        return
    data = api.current(city)
    display.render_current(data)

@cli.command()
@click.argument("city", required=False)
@click.option("--days", "-d", default=5, type=int)
def forecast(city, days):
    """Show multi-day forecast"""
    city = city or config.get_default()
    data = api.forecast(city, days)
    display.render_forecast(data)

@cli.command()
@click.argument("city", required=False)
def hourly(city):
    """Show hourly forecast"""
    city = city or config.get_default()
    data = api.hourly(city)
    display.render_hourly(data)

@cli.command()
@click.argument("city", required=False)
@click.option("--unit", type=click.Choice(["celsius", "fahrenheit"]), default=None)
def units(city, unit):
    """Set temperature units"""
    if unit:
        config.set("units", unit)
        console.print(f"[green]\u2705 Units set to {unit}[/]")
    else:
        console.print(f"Current: {config.get('units', 'celsius')}")

@cli.command()
@click.argument("city")
def set_default(city):
    """Set default city"""
    config.set("default_city", city)
    console.print(f"[green]\u2705 Default city: {city}[/]")

if __name__ == "__main__":
    cli()
