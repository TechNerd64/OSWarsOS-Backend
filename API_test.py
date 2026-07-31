# Wikipedia Testing Branch

# Overall Imports
import math
import sys

# Wikipedia Integration
import wikipediaapi
wiki = wikipediaapi.Wikipedia(
    user_agent="EvolvusOS-26 (evolvusos@gmail.com)",
    language = "en"
)
# TextRank
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.text_rank import TextRankSummarizer
import nltk

try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download("punkt")

try:
    nltk.data.find("tokenizers/punkt_tab")
except LookupError:
    nltk.download("punkt_tab")

# START of multi-line comment
'''
# Weather API
import openmeteo_requests
import pandas as pd
import requests_cache
from retry_requests import retry

# Location Conversion
from geopy.geocoders import Nominatim
geolocator = Nominatim(user_agent="evolvusos_weather_backend")
city = input("Please enter city to fetch data (Ex. Austin, Texas; London, England; San Fransisco, California):\n")
location = geolocator.geocode(city)

# Setup the Open-Meteo API client with cache and retry on error
cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)
retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)
openmeteo = openmeteo_requests.Client(session = retry_session)

# Make sure all required weather variables are listed here
# The order of variables in hourly or daily is important to assign them correctly below
url = "https://api.open-meteo.com/v1/forecast"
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

# Process first location. Add a for-loop for multiple locations or weather models
response = responses[0]
print(location.address)
print(f"Coordinates: {response.Latitude()}°N {response.Longitude()}°E")
print(f"Elevation: {response.Elevation()} m asl")
print(f"Timezone: {response.Timezone()}{response.TimezoneAbbreviation()}")
print(f"Timezone difference to GMT+0: {response.UtcOffsetSeconds()}s")

# Process current data. The order of variables needs to be the same as requested.
current = response.Current()
current_temperature_2m = current.Variables(0).Value()
current_is_day = current.Variables(1).Value()
current_precipitation = current.Variables(2).Value()

print(f"\nCurrent time: {current.Time()}")
print(f"Current temperature_2m: {math.ceil(current_temperature_2m)}")
print(f"Current is_day: {current_is_day}")
print(f"Current precipitation: {current_precipitation}")

# END of multi-line Comment
'''

# Wikipedia-Test

search_page = input("Search for a page regarding?: ")
page = wiki.page(search_page)

if page.exists():
   text = page.summary 
else:
	print("Page unknown - no page found :[")
	##Temporary until if statement is added to stop code running
	sys.exit(1) 

try:
	parser = PlaintextParser.from_string(text, Tokenizer("english"))
	summarizer = TextRankSummarizer()

	for final_text in summarizer(parser.document, 3):
	   print(final_text)
except:
	print(text)