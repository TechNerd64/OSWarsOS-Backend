# Weather API

#Overall Imports
import math

import openmeteo_requests
import requests_cache
from retry_requests import retry

# Location Conversion
from geopy.geocoders import Nominatim

geolocator = Nominatim(user_agent="evolvusos_weather_backend")
# Setup the Open-Meteo API client with cache and retry on error
cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)
retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)
openmeteo = openmeteo_requests.Client(session = retry_session)

def get_weather(city):
    # API address:
    url = "https://api.open-meteo.com/v1/forecast"
    
    location = geolocator.geocode(city)
    # Sanity check :)
    if location is None:
        return None

    # Make sure all required weather variables are listed here
    # The order of variables in hourly or daily is important to assign them correctly below
    params = {
	"latitude": location.latitude,
	"longitude": location.longitude,
	"current": ["temperature_2m", "is_day", "precipitation"],
	"timezone": "auto",
	"wind_speed_unit": "mph",
	"temperature_unit": "fahrenheit",
	"precipitation_unit": "inch",
    }
    responses = openmeteo.weather_api(url, params = params)

    response = responses[0]
    
    current = response.Current()
    current_temperature_2m = math.ceil(current.Variables(0).Value())
    current_is_day = current.Variables(1).Value()
    current_precipitation = current.Variables(2).Value()


    return {
    "address": location.address,
    "temperature": current_temperature_2m,
    "precipitation": current_precipitation,
    "is_day": current_is_day
    }
