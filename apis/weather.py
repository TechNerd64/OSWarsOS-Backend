# Weather API

#Overall Imports
import math

import openmeteo_requests

import requests_cache
from retry_requests import retry
from numpy import array


# Location Conversion
from geopy.geocoders import Nominatim

geolocator = Nominatim(user_agent="evolvusos_weather_backend")
# Setup the Open-Meteo API client with cache and retry on error
cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)
retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)
openmeteo = openmeteo_requests.Client(session = retry_session)
temp_scale = "fahrenheit"

def get_weather(city, scale):
    # API address:
    url = "https://api.open-meteo.com/v1/forecast"

    if not city or not city.strip():
        return None

    city = city.strip()

    location = geolocator.geocode(city)
    # Sanity check :)
    if location is None:
        return None
    if scale == "f":
        temp_scale = "fahrenheit"
    elif scale == "c":
        temp_scale = "celsius"
    else: 
        print("Invalid Scale argument given!")
        return "scale error"

    # Make sure all required weather variables are listed here
    # The order of variables in hourly or daily is important to assign them correctly below
    params = {
	"latitude": location.latitude,
	"longitude": location.longitude,
	"current": ["temperature_2m", "weather_code"],
    "hourly": ["temperature_2m", "weather_code"],
    "forecast_hours": 24,
	"timezone": "auto",
	"wind_speed_unit": "mph",
	"temperature_unit": temp_scale,
	"precipitation_unit": "inch",
    }
    responses = openmeteo.weather_api(url, params = params)
    response = responses[0]

    ## Current Weather
    current = response.Current()
    current_temperature_2m = math.ceil(current.Variables(0).Value())
    current_weather_code = int(current.Variables(1).Value())

    ## Hourly Weather
    hourly = response.Hourly()
    hourly_temperatures = hourly.Variables(0).ValuesAsNumpy()
    hourly_weather_code = hourly.Variables(1).ValuesAsNumpy()
    # Convert to list for easier handling
    hourly_temps = [
        math.ceil(float(temp)) for temp in hourly_temperatures
    ]
    hourly_weather_codes = [int(code) for code in hourly_weather_code]

    packet = "/".join([
    str(current_temperature_2m),
    str(current_weather_code),
    ",".join(map(str, hourly_temps)),
    ",".join(map(str, hourly_weather_codes))
    ])
    return packet
