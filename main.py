# Latest Stable Release

# General Imports
import os
from dotenv import load_dotenv
load_dotenv()
session_id = os.getenv("SESSION_ID")
sa_username = os.getenv("USERNAME")

# ScratchAttach
import scratchattach as sa
session = sa.login_by_id(session_id=session_id, username=sa_username)
cloud = session.connect_cloud("1368120581") ## Project ID of Test project
client = cloud.requests()
@client.request
def ping():
    print("Pinged request recieved successfully!")
    return "pong from backend"

@client.request
def weather(city):
    print("Weather request recieved successfully!")
    print("Fetching weather for " + city)
    weather = get_weather(city)
    return weather["temp"]

@client.event
def on_ready():
    print("Backend handler is ready to receive requests!")

client.start(thread=True) # thread=True is an optional argument. It makes the cloud requests handler run in a thread

#WeatherAPI
from apis.weather import get_weather
#WikipediaAPI
from apis.wiki import get_wiki

## city = "User Input from scratchattach" dictionary with keys: address, temp, precip
##weather = get_weather(city)

## page = "User Input from scratchattach"  get_wiki(page, 3) returns a summary of the Wikipedia page for the given topic, with a maximum of 3 sentences. If the page is flagged due to disallowed categories, it returns "Flagged". If no page is found, it returns None.
"""
wiki_summary = get_wiki(page, 3)
if wiki_summary is None:
    print("No Wikipedia page found for the topic: " + page)
elif wiki_summary == "Flagged":
    print("The Wikipedia page for the topic: '" + page + "' is flagged due to disallowed categories.")
else:
    print(wiki_summary)
"""