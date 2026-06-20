from weather.api import WeatherAPI

def test_current_returns_dict():
    api = WeatherAPI()
    result = api.current("Jakarta")
    assert isinstance(result, dict)

def test_forecast_returns_dict():
    api = WeatherAPI()
    result = api.forecast("Jakarta", 3)
    assert isinstance(result, dict)
