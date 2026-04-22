from mcp.server.fastmcp import FastMCP
import httpx
import json

mcp = FastMCP("open-meteo")

WEATHER_API_BASE_URL = "https://api.open-meteo.com/v1"
GEOCODING_API_BASE_URL = "https://geocoding-api.open-meteo.com/v1"

@mcp.tool()
async def get_forecast(
    latitude: float,
    longitude: float,
    hourly: str = None,
    daily: str = None,
    current_weather: bool = False,
    timezone: str = None,
    forecast_days: int = None,
) -> str:
    """Get weather forecast for given coordinates, including current, hourly, and daily data"""
    params = {
        "latitude": latitude,
        "longitude": longitude,
    }
    if hourly is not None:
        params["hourly"] = hourly
    if daily is not None:
        params["daily"] = daily
    if current_weather:
        params["current_weather"] = "true"
    if timezone is not None:
        params["timezone"] = timezone
    if forecast_days is not None:
        params["forecast_days"] = forecast_days

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(f"{WEATHER_API_BASE_URL}/forecast", params=params)
            response.raise_for_status()
            return json.dumps(response.json(), indent=2)
    except httpx.HTTPStatusError as e:
        return f"Error fetching forecast: HTTP Status {e.response.status_code} - {e.response.text}"
    except Exception as e:
        return f"Error fetching forecast: {e}"

@mcp.tool()
async def get_historical_weather(
    latitude: float,
    longitude: float,
    start_date: str,
    end_date: str,
    hourly: str = None,
    daily: str = None,
    timezone: str = None,
) -> str:
    """Retrieve historical weather data for a location and date range"""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date,
        "end_date": end_date,
    }
    if hourly is not None:
        params["hourly"] = hourly
    if daily is not None:
        params["daily"] = daily
    if timezone is not None:
        params["timezone"] = timezone

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(f"{WEATHER_API_BASE_URL}/archive", params=params)
            response.raise_for_status()
            return json.dumps(response.json(), indent=2)
    except httpx.HTTPStatusError as e:
        return f"Error fetching historical weather: HTTP Status {e.response.status_code} - {e.response.text}"
    except Exception as e:
        return f"Error fetching historical weather: {e}"

@mcp.tool()
async def search_locations(
    name: str,
    count: int = None,
    language: str = None,
) -> str:
    """Search for geographic locations by name, returning coordinates and metadata"""
    params = {
        "name": name,
    }
    if count is not None:
        params["count"] = count
    if language is not None:
        params["language"] = language

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(f"{GEOCODING_API_BASE_URL}/search", params=params)
            response.raise_for_status()
            return json.dumps(response.json(), indent=2)
    except httpx.HTTPStatusError as e:
        return f"Error searching locations: HTTP Status {e.response.status_code} - {e.response.text}"
    except Exception as e:
        return f"Error searching locations: {e}"

if __name__ == "__main__":
    mcp.run()
