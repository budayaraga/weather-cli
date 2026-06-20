# Weather CLI 🌤️

Beautiful terminal weather forecasts with ASCII art and rich formatting.

## Features
- Current weather conditions
- 7-day forecast
- ASCII art weather icons
- Rich colorized output
- Multiple locations support
- Metric/Imperial units
- Weather alerts
- Sunrise/sunset times

## Installation
```bash
pip install -r requirements.txt
```

## Usage
```bash
weather current "Jakarta"              # Current weather
weather forecast "Jakarta" --days 7    # 7-day forecast
weather hourly "Jakarta"               # Hourly forecast
weather compare "Jakarta" "Singapore"  # Compare cities
weather set-default "Jakarta"          # Set default location
weather                                # Default location weather
```

## License
MIT
