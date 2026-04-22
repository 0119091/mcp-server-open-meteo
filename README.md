# Open-Meteo Weather API MCP Server

This is an MCP server that provides access to the Open-Meteo Weather API for forecasts, historical weather data, and location search.

## Setup

Install dependencies using pip:

```bash
pip install -r requirements.txt
```

## Available Tools

1.  `get_forecast` - Get weather forecast for given coordinates
2.  `get_historical_weather` - Retrieve historical weather data for a date range
3.  `search_locations` - Search for geographic locations by name

## Claude Desktop Configuration

```json
{
  "mcpServers": {
    "open-meteo": {
      "command": "python",
      "args": ["path/to/server.py"]
    }
  }
}
```

**Note:** No API key is required since Open-Meteo is a free and open API.
