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
def weather():
    print("Weather request recieved successfully!")
    weather = get_weather("Dallas, Texas") # Replace "New York" with the desired city
    return weather["temp"]

@client.event
def on_ready():
    print("Backend handler is ready to receive requests!")

client.start(thread=True) # thread=True is an optional argument. It makes the cloud requests handler run in a thread

#WeatherAPI
from apis.weather import get_weather
#WikipediaAPI
from apis.wiki import get_wiki

## city = "User Input from scratchattach"
"""
Runs on dictionary with keys: address, temp, precip
"""
##weather = get_weather(city)

## page = "User Input from scratchattach"
"""
wiki_summary = get_wiki(page, 3)
if wiki_summary is None:
    print("No Wikipedia page found for the topic: " + page)
elif wiki_summary == "Flagged":
    print("The Wikipedia page for the topic: '" + page + "' is flagged due to disallowed categories.")
else:
    print(wiki_summary)
"""