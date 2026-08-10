# Latest Stable Release

#WeatherAPI
from apis.weather import get_weather
#WikipediaAPI
from apis.wiki import get_wiki, get_swiki
"""
city = input("Please enter city to fetch data (Ex. Austin, Texas; London, England; San Fransisco, California):\n")

weather = get_weather(city)
print(weather["address"])
print(weather["temp"])
print(weather["precip"])
"""
page = input("Please enter a topic to fetch wiki summary for? ")
swiki_summary = get_swiki(page, 3)
if swiki_summary is None:
    wiki_summary = get_wiki(page, 3)
    if wiki_summary is None:
        print("No Wikipedia page found for the topic: " + page)
    elif wiki_summary == "Flagged":
        print("The Wikipedia page for the topic: '" + page + "' is flagged due to disallowed categories.")
    else:
        print(wiki_summary)
else:
    print(swiki_summary)