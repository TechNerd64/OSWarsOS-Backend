# Latest Stable Release

# General Imports
import os

# Cross-File Functions
#WeatherAPI
from apis.weather import get_weather
#WikipediaAPI
from apis.wiki import get_wiki
# Database/Cloud Account Management
from database.accounts import create_account, get_account, compare_hashes, check_username


session_id = os.environ["SCRATCH_SESSION_ID"]
sa_username = os.environ["SCRATCH_USERNAME"]
main_project_id = os.environ["PROJECT_ID"]
auth_project_id = os.environ["AUTH_PROJECT_ID"]

# ScratchAttach
import scratchattach as sa
session = sa.login_by_id(session_id=session_id, username=sa_username)
# Scratch Client
scratch_cloud = session.connect_cloud(main_project_id) ## Project ID of Test project
scratch_client = scratch_cloud.requests()
#TurboWarp Client
turbowarp_cloud = session.connect_tw_cloud(main_project_id) ## Project ID of Test project
turbowarp_client = turbowarp_cloud.requests()


## Ping/Pong Requests
@scratch_client.request
def ping():
    print("Pinged request recieved successfully!")
    return "pong from backend"

@turbowarp_client.request
def ping():
    print("Pinged request recieved successfully!")
    return "pong from backend"


## Weather Requests
@scratch_client.request
def weather_temp(city):
    print("Weather request recieved successfully!")
    print("Fetching weather for " + city)
    weather = get_weather(city)
    print("Successfully fetched weather for " + city )
    return weather["temp"]

@turbowarp_client.request
def weather_temp(city):
    print("Weather request recieved successfully!")
    print("Fetching weather for " + city)
    weather = get_weather(city)
    print("Successfully fetched weather for " + city )
    return weather["temp"]

@scratch_client.request
def get_pfp(user, qual):
    print("PFP Request recieved successfully!")
    print("Fetching pfp for " + user + " with quality " + qual)
    pfp = getPfp(user, qual)
    print("Successfully fetched pfp for " + user + " with quality " + qual)
    return pfp

@turbowarp_client.request
def get_pfp(user, qual):
    print("PFP Request recieved successfully!")
    print("Fetching pfp for " + user + " with quality " + qual)
    pfp = getPfp(user, qual)
    print("Successfully fetched pfp for " + user + " with quality " + qual)
    return pfp


## Cloud Accounts
@scratch_client.request
def make_account(username, password_hash):
    print("Account creation request recieved successfully!")
    if check_username(username):
        print("Username already exists: " + username)
        return False
    else:
        success = create_account(username, password_hash)
        if success:
            print("Account created successfully for username: " + username)
            return True
        else:
            print("Account creation failed for username: " + username)
            return False

@turbowarp_client.request
def make_account(username, password_hash):
    print("Account creation request recieved successfully!")
    if check_username(username):
        print("Username already exists: " + username)
        return False
    else:
        success = create_account(username, password_hash)
        if success:
            print("Account created successfully for username: " + username)
            return True
        else:
            print("Account creation failed for username: " + username)
            return False

@scratch_client.request
def verify_password(username, scratch_hash):
    print("Password verification request recieved successfully!")
    if not check_username(username):
        print("Username does not exist: " + username)
        return False
    else:
        is_valid = compare_hashes(username, scratch_hash)
        if is_valid:
            print("Password verified successfully for username: " + username)
            return True
        else:
            print("Password verification failed for username: " + username)
            return False

@turbowarp_client.request
def verify_password(username, scratch_hash):
    print("Password verification request recieved successfully!")
    if not check_username(username):
        print("Username does not exist: " + username)
        return False
    else:
        is_valid = compare_hashes(username, scratch_hash)
        if is_valid:
            print("Password verified successfully for username: " + username)
            return True
        else:
            print("Password verification failed for username: " + username)
            return False




## Backend Start
@scratch_client.event
def on_ready():
    print("Backend handler is ready to receive requests!")

@turbowarp_client.event
def on_ready():
    print("Backend handler is ready to receive requests!")

scratch_client.start(thread=True) # thread=True is an optional argument. It makes the cloud requests handler run in a thread
turbowarp_client.start(thread=True) # thread=True is an optional argument. It makes the cloud requests handler run in a thread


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
