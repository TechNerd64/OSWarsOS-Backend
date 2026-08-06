# Latest Stable Release

#WeatherAPI
from apis.weather import get_weather

city = input("Please enter city to fetch data (Ex. Austin, Texas; London, England; San Fransisco, California):\n")

weather = get_weather(city)
print()
print(weather["address"])
print(weather["temp"])
print(weather["precip"])